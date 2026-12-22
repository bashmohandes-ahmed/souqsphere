INSERT INTO categories (status,payload) VALUES ('active','{"seed":"categories"}') ON CONFLICT DO NOTHING;
