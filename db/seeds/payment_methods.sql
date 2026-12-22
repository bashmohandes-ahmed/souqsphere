INSERT INTO payment_methods (status,payload) VALUES ('active','{"seed":"payment_methods"}') ON CONFLICT DO NOTHING;
