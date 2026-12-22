INSERT INTO analytics (status,payload) VALUES ('active','{"seed":"analytics"}') ON CONFLICT DO NOTHING;
