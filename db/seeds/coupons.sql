INSERT INTO coupons (status,payload) VALUES ('active','{"seed":"coupons"}') ON CONFLICT DO NOTHING;
