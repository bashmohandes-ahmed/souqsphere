INSERT INTO review_votes (status,payload) VALUES ('active','{"seed":"review_votes"}') ON CONFLICT DO NOTHING;
