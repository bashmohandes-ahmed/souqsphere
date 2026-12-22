INSERT INTO subscriptions (status,payload) VALUES ('active','{"seed":"subscriptions"}') ON CONFLICT DO NOTHING;
