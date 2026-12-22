INSERT INTO admin (status,payload) VALUES ('active','{"seed":"admin"}') ON CONFLICT DO NOTHING;
