INSERT INTO compliance (status,payload) VALUES ('active','{"seed":"compliance"}') ON CONFLICT DO NOTHING;
