INSERT INTO shipments (status,payload) VALUES ('active','{"seed":"shipments"}') ON CONFLICT DO NOTHING;
