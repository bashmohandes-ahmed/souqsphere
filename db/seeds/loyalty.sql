INSERT INTO loyalty (status,payload) VALUES ('active','{"seed":"loyalty"}') ON CONFLICT DO NOTHING;
