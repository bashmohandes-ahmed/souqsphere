INSERT INTO giftcards (status,payload) VALUES ('active','{"seed":"giftcards"}') ON CONFLICT DO NOTHING;
