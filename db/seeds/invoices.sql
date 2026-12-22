INSERT INTO invoices (status,payload) VALUES ('active','{"seed":"invoices"}') ON CONFLICT DO NOTHING;
