INSERT INTO orders (status,payload) VALUES ('active','{"seed":"orders"}') ON CONFLICT DO NOTHING;
