import os
import sys
from datetime import datetime, timezone
from typing import Literal, Optional
from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq
from pydantic import BaseModel, Field
from db import connect, mongo
from rag import answer_question
from rules import is_urgent, is_do_not_call, is_vague

load_dotenv()

QUESTIONS = ["What problem is the appliance having?",
             "Please tell me a landmark near your address.",
             "Which time do you prefer: 09-11, 11-13, 14-16 or 16-18?"]

class Details(BaseModel):
    problem: Optional[str] = Field(description="Appliance problem, in English")
    landmark: Optional[str] = Field(description="Address landmark")
    preferred_slot: Optional[Literal["09-11", "11-13", "14-16", "16-18"]] = Field(
        description="Null unless the customer clearly picks one slot")
    unclear: bool = Field(description="True if any answer is vague or contradictory")
    not_home: bool = Field(description="True if the customer will not be home")
    urgent: bool = Field(description="True for any safety risk")
    do_not_call: bool = Field(description="True if the customer wants no more calls")
    customer_question: Optional[str] = Field(description="A question the customer asked")

PROMPT = ChatPromptTemplate.from_messages([
    ("system", "Extract repair visit details from this call. The customer may use "
               "English, Hindi or a mix. Never guess: use null if not stated."),
    ("human", "{transcript}"),
])

def extract(transcript):
    llm = ChatGroq(model=os.environ["GROQ_MODEL"], temperature=0)
    chain = PROMPT | llm.with_structured_output(Details, method="json_schema", strict=True)
    return chain.with_retry(stop_after_attempt=2).invoke({"transcript": transcript})

def slot_is_full(conn, slot, customer_id):
    taken, techs = conn.execute(
        "SELECT (SELECT count(*) FROM visits WHERE slot = %s AND status <> 'cancelled' "
        "AND customer_id <> %s), (SELECT count(*) FROM technicians)",
        (slot, customer_id)).fetchone()
    return taken >= techs

def run_details(conn, customer_id, choice, ask=input, say=print):
    lines, answers = [], []
    for question in QUESTIONS:
        say(question)
        answer = ask("Customer: ").strip()
        answers.append(answer)
        lines += [f"Agent: {question}", f"Customer: {answer}"]
        if is_urgent(answer) or is_do_not_call(answer):
            break

    transcript = "\n".join(lines)
    said = " ".join(answers)
    try:
        data = extract(transcript).model_dump()
    except Exception as error:
        data = {"error": str(error)}

    urgent = is_urgent(said) or data.get("urgent", False)
    blocked = is_do_not_call(said) or data.get("do_not_call", False)

    question = data.get("customer_question")
    found = False
    if question:
        reply = answer_question(question)
        found = reply.found
        say(reply.answer if found else "I don't know that. A person will call you.")

    wanted = data.get("preferred_slot")
    full = bool(wanted) and slot_is_full(conn, wanted, customer_id)
    if full:
        free = [s for s in ["09-11", "11-13", "14-16", "16-18"]
                if not slot_is_full(conn, s, customer_id)]
        say(f"Sorry, {wanted} is full. Free slots: {', '.join(free) or 'none'}. "
            "A person will call you to confirm.")

    checks = {
        "urgent safety risk": urgent,
        "asked not to be called": blocked,
        "will not be home": data.get("not_home"),
        "unclear answer": data.get("unclear") or is_vague(said),
        "unanswered question": bool(question) and not found,
        "requested slot is full": full,
        "no new slot given": choice == "reschedule" and not wanted,
        "extraction failed": "error" in data,
    }
    reasons = [name for name, hit in checks.items() if hit]

    if urgent:
        say("Please stop using the appliance and keep away from it. A person will call you.")
    if blocked:
        conn.execute("UPDATE customers SET do_not_call = TRUE WHERE id = %s", (customer_id,))
        say("Understood. We will not call you again.")

    record = {"customer_id": customer_id, "choice": choice, "transcript": transcript,
              "extracted": data, "needs_human": bool(reasons), "reasons": reasons,
              "created_at": datetime.now(timezone.utc)}
    mongo().details.insert_one(dict(record))
    return record

if __name__ == "__main__":
    with connect() as conn:
        result = run_details(conn, int(sys.argv[1]), sys.argv[2])
    print(result["extracted"])
    print("Needs human:", result["reasons"])