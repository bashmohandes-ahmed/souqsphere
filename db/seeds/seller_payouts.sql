INSERT INTO seller_payouts (status,payload) VALUES ('active','{"seed":"seller_payouts"}') ON CONFLICT DO NOTHING;
