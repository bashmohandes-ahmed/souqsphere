INSERT INTO price_history (status,payload) VALUES ('active','{"seed":"price_history"}') ON CONFLICT DO NOTHING;
