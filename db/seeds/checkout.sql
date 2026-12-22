INSERT INTO checkout (status,payload) VALUES ('active','{"seed":"checkout"}') ON CONFLICT DO NOTHING;
