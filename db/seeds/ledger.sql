INSERT INTO ledger (status,payload) VALUES ('active','{"seed":"ledger"}') ON CONFLICT DO NOTHING;
