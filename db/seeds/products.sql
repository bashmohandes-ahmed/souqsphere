INSERT INTO products (status,payload) VALUES ('active','{"seed":"products"}') ON CONFLICT DO NOTHING;
