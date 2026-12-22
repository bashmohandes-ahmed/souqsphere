INSERT INTO notifications (status,payload) VALUES ('active','{"seed":"notifications"}') ON CONFLICT DO NOTHING;
