# Voice AI Agent: repair visit confirmation

A text simulation of calls that confirm tomorrow's repair visits, collect details and build the technician schedule.

See [DESIGN.md](DESIGN.md) (flow and integration), [results.md](results.md) (8 test cases), [samples.jsonl](samples.jsonl) and [traces.md](traces.md).

## Setup (Windows PowerShell, Python 3.11, Docker)

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
docker compose up -d
docker compose cp db/init.sql postgres:/tmp/init.sql
docker compose exec postgres psql -U agent -d repairs -f /tmp/init.sql
```

Create `.env`:

```
GROQ_API_KEY=
GROQ_MODEL=openai/gpt-oss-20b
LANGSMITH_TRACING=true
LANGSMITH_API_KEY=
LANGSMITH_PROJECT=voice-ai-agent
# set LANGSMITH_ENDPOINT if your account is not in the default region
Database queries: [QUERIES.md](QUERIES.md).
```

## Run

```powershell
python graph.py 1 2 3   # simulate three calls
python run_tests.py     # 8 test cases (resets the data)
```

## Databases

**PostgreSQL** holds customers, visits, technicians, waiting list, call responses and the schedule. This data is structured and related, and needs constraints and transactions.

**MongoDB** holds transcripts, extracted JSON, decision logs and handoffs. These are nested documents whose shape can change.

**No double booking:** `UNIQUE (technician_id, visit_date, slot)` on `schedule`.

## Design choices
- The LLM extracts details from free text; code makes the scheduling decisions.
- Safety, do-not-call and repair cost questions also have keyword rules.
- A failed model call sends the case to a human.

## Assumptions
- Each technician has four slots: 09-11, 11-13, 14-16, 16-18.
- Rescheduling means another slot on the same day.
- Unclear cases hold their original slot until a person decides.

## Limitations
- Text only: no telephony or speech.
- Keyword rules cover only the listed Hindi and English phrases.
- No delayed retry for unanswered calls.
- The agent lists free slots, but a person confirms the new time.
- LLM extraction can vary between runs.