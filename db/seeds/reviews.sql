INSERT INTO reviews (status,payload) VALUES ('active','{"seed":"reviews"}') ON CONFLICT DO NOTHING;
