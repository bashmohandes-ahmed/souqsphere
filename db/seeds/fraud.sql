INSERT INTO fraud (status,payload) VALUES ('active','{"seed":"fraud"}') ON CONFLICT DO NOTHING;
