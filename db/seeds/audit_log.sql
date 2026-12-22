INSERT INTO audit_log (status,payload) VALUES ('active','{"seed":"audit_log"}') ON CONFLICT DO NOTHING;
