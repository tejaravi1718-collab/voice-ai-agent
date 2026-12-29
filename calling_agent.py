import sys
from db import connect
from rules import is_urgent, is_do_not_call

MENU = "Press 1 to confirm tomorrow's visit, 2 to cancel, 3 to reschedule."
CHOICES = {
    "1": ("confirm", "confirmed", "Thank you, your visit is confirmed."),
    "2": ("cancel", "cancelled", "Your visit is cancelled."),
    "3": ("reschedule", "reschedule_requested", "Sure, we will find another time."),
}

def save(conn, customer_id, response, status):
    conn.execute("INSERT INTO call_responses (customer_id, response) VALUES (%s, %s)",
                 (customer_id, response))
    if status:
        conn.execute("UPDATE visits SET status = %s WHERE customer_id = %s",
                     (status, customer_id))

def call_customer(conn, customer_id, ask=input, say=print):
    row = conn.execute(
        "SELECT c.name, c.do_not_call, v.slot, v.appliance FROM customers c "
        "JOIN visits v ON v.customer_id = c.id WHERE c.id = %s", (customer_id,)
    ).fetchone()
    if row is None:
        raise ValueError(f"No visit for customer {customer_id}")
    name, blocked, slot, appliance = row
    if blocked:
        return "do_not_call"

    say(f"Hello {name}, about your {appliance} repair tomorrow, {slot}.")
    wrong = silent = 0
    while True:
        say(MENU)
        reply = ask("Customer (Enter = no answer): ").strip()

        if reply in CHOICES:
            response, status, message = CHOICES[reply]
            say(message)
            save(conn, customer_id, response, status)
            return response

        if is_do_not_call(reply):
            conn.execute("UPDATE customers SET do_not_call = TRUE WHERE id = %s",
                         (customer_id,))
            say("Understood. We will not call you again.")
            save(conn, customer_id, "do_not_call", "needs_human")
            return "do_not_call"

        if is_urgent(reply):
            say("Please stop using the appliance and keep away from it. If you smell gas, "
                "open windows, touch no switches and leave. A person will contact you.")
            save(conn, customer_id, "urgent", "needs_human")
            return "urgent"

        if reply == "":
            silent += 1
            save(conn, customer_id, "no_answer", "no_answer")
            if silent == 2:
                return "no_answer"
        else:
            wrong += 1
            save(conn, customer_id, "wrong_key", None)
            if wrong == 3:
                say("A team member will call you.")
                save(conn, customer_id, "handoff", "needs_human")
                return "handoff"
            say("Sorry, that is not a valid choice.")

if __name__ == "__main__":
    with connect() as conn:
        call_customer(conn, int(sys.argv[1]))