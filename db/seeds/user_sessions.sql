INSERT INTO user_sessions (status,payload) VALUES ('active','{"seed":"user_sessions"}') ON CONFLICT DO NOTHING;
