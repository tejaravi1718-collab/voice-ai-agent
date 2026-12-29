# Design

## Agent flow

```mermaid
flowchart TD
    P[Pick next customer] --> C[Calling agent]
    C -->|confirm or reschedule| D[Detail agent + FAQ RAG]
    C -->|no answer, wrong key, urgent, do not call| H[Human handoff]
    C -->|cancel| N{More customers?}
    D -->|problem found| H
    D -->|all clear| N
    H --> N
    N -->|yes| P
    N -->|no| S[Decision agent: schedule]
```

## Integration with a booking platform

```mermaid
flowchart LR
    B[Booking platform] -->|GET tomorrow's visits| A[Agent service]
    A -->|start call| T[Telephony provider]
    T -->|webhook: key press, speech, call status| A
    A --> PG[(PostgreSQL)]
    A --> M[(MongoDB)]
    A -->|POST final schedule| B
    A -->|handoff| Q[Human queue]
```

**APIs (proposed)**
- `GET /visits?date=` on the booking platform
- `PUT /schedule/{date}` to send back the final schedule
- `POST /webhooks/call` for telephony events
- `POST /webhooks/booking` for changes made on the platform

**Tables:** customers, technicians, visits, waiting_list, call_responses, schedule.
MongoDB: details (transcript and JSON), decisions, handoffs.

**Failure handling**

| Failure | Response |
|---|---|
| No answer | Retry later, then human |
| Duplicate webhook | Ignore using a unique call event ID |
| LLM error or bad output | Retry once, then human |
| Double booking | Rejected by a database unique constraint |
| Booking platform down | Retry with increasing delays, then alert staff |
| Database down | Stop placing calls and alert staff |