import psycopg
from db import connect

with connect() as conn:
    tech, day, slot = conn.execute(
        "SELECT technician_id, visit_date, slot FROM schedule ORDER BY id LIMIT 1").fetchone()
    customer = conn.execute(
        "SELECT id FROM customers WHERE id NOT IN (SELECT customer_id FROM schedule) "
        "ORDER BY id LIMIT 1").fetchone()[0]
    print(f"Trying to book technician {tech} at {slot} a second time...")
    try:
        conn.execute(
            "INSERT INTO schedule (technician_id, customer_id, visit_date, slot, reason) "
            "VALUES (%s, %s, %s, %s, 'double booking test')", (tech, customer, day, slot))
        print("FAIL: the duplicate was accepted")
    except psycopg.errors.UniqueViolation as error:
        print("PASS: rejected by", error.diag.constraint_name)