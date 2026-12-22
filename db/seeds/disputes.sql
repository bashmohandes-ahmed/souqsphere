INSERT INTO disputes (status,payload) VALUES ('active','{"seed":"disputes"}') ON CONFLICT DO NOTHING;
