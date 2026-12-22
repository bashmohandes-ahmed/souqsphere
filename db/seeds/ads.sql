INSERT INTO ads (status,payload) VALUES ('active','{"seed":"ads"}') ON CONFLICT DO NOTHING;
