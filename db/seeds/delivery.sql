INSERT INTO delivery (status,payload) VALUES ('active','{"seed":"delivery"}') ON CONFLICT DO NOTHING;
