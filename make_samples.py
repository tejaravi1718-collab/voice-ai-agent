import json

FIELDS = ["problem", "landmark", "preferred_slot", "unclear", "not_home",
          "urgent", "do_not_call", "customer_question"]

def row(reply, problem=None, landmark=None, slot=None, unclear=False,
        not_home=False, urgent=False, dnc=False, question=None):
    values = [problem, landmark, slot, unclear, not_home, urgent, dnc, question]
    output = json.dumps(dict(zip(FIELDS, values)), ensure_ascii=False)
    return {"messages": [{"role": "user", "content": reply},
                         {"role": "assistant", "content": output}]}

ROWS = [
    row("AC is not cooling, near SBI bank, 9 to 11 please", "AC not cooling", "SBI bank", "09-11"),
    row("Fridge thanda nahi kar raha, mandir ke paas, 2 se 4 baje", "Fridge not cooling", "temple", "14-16"),
    row("वॉशिंग मशीन घूम नहीं रही, स्कूल के सामने", "Washing machine not spinning", "school"),
    row("Come sometime after lunch, maybe", unclear=True),
    row("Actually, I will not be home", not_home=True),
    row("There is a burning smell from the AC", "Burning smell from AC", urgent=True),
    row("Geyser se dhuan aa raha hai", "Smoke from geyser", urgent=True),
    row("Do not call me again", dnc=True),
    row("TV has no sound. How much will it cost?", "TV has no sound", question="How much will it cost?"),
    row("Shaam ko 4 se 6, park ke bagal mein", landmark="park", slot="16-18"),
]

with open("samples.jsonl", "w", encoding="utf-8") as file:
    for item in ROWS:
        file.write(json.dumps(item, ensure_ascii=False) + "\n")
print(len(ROWS), "samples written")