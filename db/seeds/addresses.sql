INSERT INTO addresses (status,payload) VALUES ('active','{"seed":"addresses"}') ON CONFLICT DO NOTHING;
