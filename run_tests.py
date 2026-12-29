from graph import build
from db import connect, mongo

OK = ["AC is not cooling", "near SBI bank", "09-11"]
CASES = [
    ("Presses 7", ["7", "7", "7"], "handoff"),
    ("Does not answer", ["", ""], "no_answer"),
    ("Confirms, then will not be home",
     ["1", "Actually, I will not be home", "near SBI bank", "09-11"], "will not be home"),
    ("Vague time",
     ["1", OK[0], OK[1], "Come sometime after lunch, maybe"], "unclear answer"),
    ("Asks for a full slot", ["3", OK[0], OK[1], "11-13"], "requested slot is full"),
    ("Burning smell", ["1", "There is a burning smell from the AC"], "urgent safety risk"),
    ("Asks repair cost",
     ["1", "AC is not cooling. How much will the repair cost?", OK[1], OK[2]],
     "unanswered question"),
    ("Do not call me again", ["Do not call me again"], "do_not_call"),
]

def run(conn, store, inputs):
    with open("db/init.sql", encoding="utf-8") as file:
        conn.execute(file.read())
    store.client.drop_database(store.name)
    replies, lines = list(inputs), []

    def say(text):
        lines.append(f"Agent: {text}")

    def ask(_):
        reply = replies.pop(0) if replies else ""
        lines.append(f"Customer: {reply or '(no answer)'}")
        return reply

    build(conn, store, ask, say).invoke({"queue": [1]}, {"recursion_limit": 100})
    handoff = store.handoffs.find_one({"customer_id": 1}) or {}
    return handoff.get("reasons", []), lines

if __name__ == "__main__":
    report, passed = ["# Test results", ""], 0
    with connect() as conn:
        store = mongo()
        for number, (name, inputs, expected) in enumerate(CASES, 1):
            reasons, lines = run(conn, store, inputs)
            ok = expected in reasons
            passed += ok
            result = f"Case {number}: {name} - {'PASS' if ok else 'FAIL'} {reasons}"
            print(result)
            report += [f"## {result}", "```", *lines, "```", ""]
    with open("results.md", "w", encoding="utf-8") as file:
        file.write("\n".join(report))
    print(f"{passed}/{len(CASES)} passed")