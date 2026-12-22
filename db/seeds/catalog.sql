INSERT INTO catalog (status,payload) VALUES ('active','{"seed":"catalog"}') ON CONFLICT DO NOTHING;
