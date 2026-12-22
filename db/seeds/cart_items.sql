INSERT INTO cart_items (status,payload) VALUES ('active','{"seed":"cart_items"}') ON CONFLICT DO NOTHING;
