INSERT INTO search_index (status,payload) VALUES ('active','{"seed":"search_index"}') ON CONFLICT DO NOTHING;
