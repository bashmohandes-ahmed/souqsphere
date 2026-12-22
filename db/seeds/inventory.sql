INSERT INTO inventory (status,payload) VALUES ('active','{"seed":"inventory"}') ON CONFLICT DO NOTHING;
