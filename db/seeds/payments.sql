INSERT INTO payments (status,payload) VALUES ('active','{"seed":"payments"}') ON CONFLICT DO NOTHING;
