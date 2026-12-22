INSERT INTO pricing (status,payload) VALUES ('active','{"seed":"pricing"}') ON CONFLICT DO NOTHING;
