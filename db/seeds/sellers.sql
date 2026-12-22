INSERT INTO sellers (status,payload) VALUES ('active','{"seed":"sellers"}') ON CONFLICT DO NOTHING;
