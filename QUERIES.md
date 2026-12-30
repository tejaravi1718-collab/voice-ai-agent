# Database queries

Run `python graph.py 1 2 3` first so there is data.

## PostgreSQL: tomorrow's schedule by technician

Schema: [db/init.sql](db/init.sql)

```sql
SELECT t.name AS technician, s.slot, c.name AS customer, s.reason
FROM schedule s
JOIN technicians t ON t.id = s.technician_id
JOIN customers c ON c.id = s.customer_id
WHERE s.visit_date = (now() AT TIME ZONE 'Asia/Kolkata')::date + 1
ORDER BY t.name, s.slot;
```

## MongoDB: one saved document

```javascript
db.details.findOne()
```

## MongoDB: cases sent to a human

```javascript
db.decisions.find({ needs_human: true }, { _id: 0, customer_id: 1, reason: 1 })
```

## Double booking check

```powershell
python double_booking_test.py
```