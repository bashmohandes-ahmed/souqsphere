INSERT INTO auth (status,payload) VALUES ('active','{"seed":"auth"}') ON CONFLICT DO NOTHING;
