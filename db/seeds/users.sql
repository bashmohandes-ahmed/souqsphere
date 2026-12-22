INSERT INTO users (status,payload) VALUES ('active','{"seed":"users"}') ON CONFLICT DO NOTHING;
