import sys
from datetime import datetime, timezone
from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from calling_agent import call_customer
from detail_agent import run_details
from decision_agent import decide
from db import connect, mongo

class State(TypedDict):
    queue: list[int]
    customer_id: int
    choice: str
    reasons: list[str]

def build(conn, store, ask=input, say=print):
    def pick(s):
        return {"customer_id": s["queue"][0], "queue": s["queue"][1:],
                "choice": "", "reasons": []}

    def call(s):
        return {"choice": call_customer(conn, s["customer_id"], ask, say)}

    def detail(s):
        record = run_details(conn, s["customer_id"], s["choice"], ask, say)
        return {"reasons": record["reasons"]}

    def handoff(s):
        if s["reasons"]:
            conn.execute("UPDATE visits SET status = 'needs_human' WHERE customer_id = %s",
                         (s["customer_id"],))
        store.handoffs.insert_one({"customer_id": s["customer_id"],
                                   "reasons": s["reasons"] or [s["choice"]],
                                   "created_at": datetime.now(timezone.utc)})
        say("[Sent to a human]")
        return {}
    
    def schedule(s):
        for e in decide(conn, store):
            say(f"{e['customer_id']} {e['action']} - {e['reason']}")
        return {}

    def next_step(s):
        return "pick" if s["queue"] else "schedule"

    def after_call(s):
        if s["choice"] in ("confirm", "reschedule"):
            return "detail"
        return next_step(s) if s["choice"] == "cancel" else "handoff"

    def after_detail(s):
        return "handoff" if s["reasons"] else next_step(s)

    g = StateGraph(State)
    for node in (pick, call, detail, handoff, schedule):
        g.add_node(node.__name__, node)
    g.add_edge(START, "pick")
    g.add_edge("pick", "call")
    g.add_conditional_edges("call", after_call, ["detail", "handoff", "pick", "schedule"])
    g.add_conditional_edges("detail", after_detail, ["handoff", "pick", "schedule"])
    g.add_conditional_edges("handoff", next_step, ["pick", "schedule"])
    g.add_edge("schedule", END)
    return g.compile()

if __name__ == "__main__":
    with connect() as conn:
        ids = [int(x) for x in sys.argv[1:]] or [1, 2, 3]
        build(conn, mongo()).invoke({"queue": ids}, {"recursion_limit": 100})