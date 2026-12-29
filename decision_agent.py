from datetime import datetime, timezone
from db import connect, mongo

SLOTS = ["09-11", "11-13", "14-16", "16-18"]

def decide(conn, store):
    techs = conn.execute("SELECT id FROM technicians ORDER BY id").fetchall()
    free = {slot: [t[0] for t in techs] for slot in SLOTS}
    day = conn.execute("SELECT visit_date FROM visits LIMIT 1").fetchone()[0]
    visits = conn.execute(
        "SELECT customer_id, slot, status FROM visits ORDER BY id").fetchall()
    plan, log = [], []

    def note(customer_id, action, reason, human=False):
        log.append({"customer_id": customer_id, "action": action, "reason": reason,
                    "needs_human": human, "created_at": datetime.now(timezone.utc)})

    def book(customer_id, slot, reason):
        plan.append((free[slot].pop(0), customer_id, day, slot, reason))
        note(customer_id, "scheduled", f"{slot}: {reason}")

    stay, move = [], []
    for customer_id, slot, status in visits:
        detail = store.details.find_one({"customer_id": customer_id},
                                        sort=[("created_at", -1)]) or {}
        problems = detail.get("reasons", [])
        wanted = detail.get("extracted", {}).get("preferred_slot")
        if status == "cancelled":
            note(customer_id, "cancelled", "Customer cancelled, slot freed")
        elif problems or status not in ("confirmed", "reschedule_requested") or (
                status == "reschedule_requested" and not wanted):
            if free[slot]:
                free[slot].pop(0)   # hold the slot until a person decides
            why = ", ".join(problems) or ("not called yet" if status == "booked" else f"status is {status}")
            note(customer_id, "human", f"{why}; slot {slot} held", True)
        elif wanted and wanted != slot:
            move.append((customer_id, wanted))
        else:
            stay.append((customer_id, slot))

    for customer_id, slot in stay:
        book(customer_id, slot, "Confirmed, keeps booked time")
    for customer_id, wanted in move:
        if free[wanted]:
            book(customer_id, wanted, "Moved to the requested time")
        else:
            options = [s for s in SLOTS if free[s]]
            note(customer_id, "human", f"{wanted} is full, offer {options}", True)

    waiting = conn.execute(
        "SELECT w.customer_id, w.preferred_slot FROM waiting_list w "
        "JOIN customers c ON c.id = w.customer_id "
        "WHERE NOT c.do_not_call ORDER BY w.id").fetchall()
    for customer_id, slot in waiting:
        if free[slot]:
            book(customer_id, slot, "From waiting list, fills a free slot")
        else:
            note(customer_id, "waiting", f"{slot} is full, stays on waiting list")

    with conn.transaction():
        conn.execute("DELETE FROM schedule WHERE visit_date = %s", (day,))
        for row in plan:
            conn.execute(
                "INSERT INTO schedule (technician_id, customer_id, visit_date, slot, reason) "
                "VALUES (%s, %s, %s, %s, %s)", row)
    store.decisions.delete_many({})
    store.decisions.insert_many([dict(entry) for entry in log])
    return log

if __name__ == "__main__":
    with connect() as conn:
        for entry in decide(conn, mongo()):
            print(entry["customer_id"], entry["action"], "-", entry["reason"])