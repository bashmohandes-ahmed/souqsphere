INSERT INTO warehouses (status,payload) VALUES ('active','{"seed":"warehouses"}') ON CONFLICT DO NOTHING;
