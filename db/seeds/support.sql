INSERT INTO support (status,payload) VALUES ('active','{"seed":"support"}') ON CONFLICT DO NOTHING;
