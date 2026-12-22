-- migration 17: coupons
CREATE TABLE IF NOT EXISTS coupons (id UUID PRIMARY KEY DEFAULT gen_random_uuid(), status TEXT NOT NULL DEFAULT 'active', amount_cents BIGINT NOT NULL DEFAULT 0, payload JSONB NOT NULL DEFAULT '{}', created_at TIMESTAMPTZ NOT NULL DEFAULT now());
