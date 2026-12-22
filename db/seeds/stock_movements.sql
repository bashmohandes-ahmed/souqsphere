INSERT INTO stock_movements (status,payload) VALUES ('active','{"seed":"stock_movements"}') ON CONFLICT DO NOTHING;
