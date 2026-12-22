INSERT INTO otp_codes (status,payload) VALUES ('active','{"seed":"otp_codes"}') ON CONFLICT DO NOTHING;
