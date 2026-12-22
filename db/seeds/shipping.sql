INSERT INTO shipping (status,payload) VALUES ('active','{"seed":"shipping"}') ON CONFLICT DO NOTHING;
