DROP TABLE IF EXISTS schedule, call_responses, waiting_list, visits, technicians, customers;

CREATE TABLE customers (
    id          INT PRIMARY KEY,
    name        TEXT NOT NULL,
    phone       TEXT NOT NULL,
    do_not_call BOOLEAN NOT NULL DEFAULT FALSE
);

CREATE TABLE technicians (
    id   INT PRIMARY KEY,
    name TEXT NOT NULL
);

CREATE TABLE visits (
    id          INT PRIMARY KEY,
    customer_id INT NOT NULL REFERENCES customers(id),
    visit_date  DATE NOT NULL,
    slot        TEXT NOT NULL CHECK (slot IN ('09-11','11-13','14-16','16-18')),
    appliance   TEXT NOT NULL,
    status      TEXT NOT NULL DEFAULT 'booked'
);

CREATE TABLE waiting_list (
    id             INT PRIMARY KEY,
    customer_id    INT NOT NULL REFERENCES customers(id),
    appliance      TEXT NOT NULL,
    preferred_slot TEXT NOT NULL CHECK (preferred_slot IN ('09-11','11-13','14-16','16-18'))
);

CREATE TABLE call_responses (
    id          SERIAL PRIMARY KEY,
    customer_id INT NOT NULL REFERENCES customers(id),
    response    TEXT NOT NULL,
    created_at  TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE schedule (
    id            SERIAL PRIMARY KEY,
    technician_id INT NOT NULL REFERENCES technicians(id),
    customer_id   INT NOT NULL REFERENCES customers(id),
    visit_date    DATE NOT NULL,
    slot          TEXT NOT NULL CHECK (slot IN ('09-11','11-13','14-16','16-18')),
    reason        TEXT NOT NULL,
    UNIQUE (technician_id, visit_date, slot),
    UNIQUE (customer_id, visit_date)
);

INSERT INTO customers (id, name, phone) VALUES
(1,'Asha Rao','+91-00000-00001'), (2,'Vikram Singh','+91-00000-00002'),
(3,'Meena Iyer','+91-00000-00003'), (4,'Imran Khan','+91-00000-00004'),
(5,'Priya Nair','+91-00000-00005'), (6,'Rahul Verma','+91-00000-00006'),
(7,'Sunita Das','+91-00000-00007'), (8,'Karan Mehta','+91-00000-00008'),
(9,'Farah Ali','+91-00000-00009'), (10,'Deepak Joshi','+91-00000-00010'),
(11,'Neha Gupta','+91-00000-00011'), (12,'Arjun Pillai','+91-00000-00012'),
(13,'Ritu Sharma','+91-00000-00013'), (14,'Sanjay Kulkarni','+91-00000-00014');

INSERT INTO technicians VALUES (1,'Ramesh'), (2,'Suresh'), (3,'Mahesh');

INSERT INTO visits (id, customer_id, visit_date, slot, appliance)
SELECT v.id, v.id, (now() AT TIME ZONE 'Asia/Kolkata')::date + 1, v.slot, v.appliance
FROM (VALUES
(1,'09-11','AC'), (2,'09-11','Fridge'), (3,'09-11','Washing machine'),
(4,'11-13','Microwave'), (5,'11-13','AC'), (6,'11-13','Geyser'),
(7,'14-16','Fridge'), (8,'14-16','TV'),
(9,'16-18','Washing machine'), (10,'16-18','AC')
) AS v(id, slot, appliance);

INSERT INTO waiting_list VALUES
(1,11,'AC','09-11'), (2,12,'Fridge','11-13'),
(3,13,'Geyser','14-16'), (4,14,'TV','16-18');