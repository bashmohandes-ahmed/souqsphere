INSERT INTO recommendations (status,payload) VALUES ('active','{"seed":"recommendations"}') ON CONFLICT DO NOTHING;
