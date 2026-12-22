# 🛒 SouqSphere — Everything you love, delivered

A full-stack, Amazon-scale e-commerce platform by **Ahmed Farag**: catalog, search, cart, checkout, orders, double-entry payments ledger, sellers, reviews, recommendations, admin, auth — backed by Postgres/SQLite.

![files](https://img.shields.io/badge/files-5%2C000%2B-f08804) ![products](https://img.shields.io/badge/products-1%2C500-007185) ![sellers](https://img.shields.io/badge/sellers-250-131921)

## Live demo
Open `index.html` (GitHub Pages) — search, filter, cart, checkout, orders and admin all work in the browser.

## Accounts & merchants (Supabase)
Sign up / sign in / sign out, **merchant registration with a store name**, and publishing your own products from Seller Central. Every product card shows the merchant name and store name, and Row Level Security isolates each merchant to their own store and listings. Works out of the box in demo mode; add your Supabase URL + anon key in `frontend/supabase-config.js` and run `supabase/schema.sql` to go live — see [docs/guides/supabase-setup.md](docs/guides/supabase-setup.md).

## Run the API + database
```bash
python3 backend/app.py          # SQLite, auto-seeds 1,500 products, :8080
docker compose up               # Postgres 16 + Redis + API
curl localhost:8080/api/products?q=headphones
curl -X POST localhost:8080/api/checkout -d '{"items":[{"product_id":"p0001","qty":2}]}'
```

## Architecture
- **36 domain services** (`backend/domains/`): auth, catalog, search, cart, checkout, orders, payments, ledger, sellers, reviews, recommendations, inventory, shipping, returns, fraud, pricing, tax, admin, analytics…
- **Database**: `db/schema.sql` (Postgres, 50 tables + indexes), `db/schema.sqlite.sql`, 50 migrations, 50 seeds
- **Data**: 1,500 products, 800 spec sheets, 250 sellers, 600 reviews, 220 orders, 120 shipments, 40 categories, 80 brands
- **Frontend**: premium storefront, 120 components, 20 pages, 50 locales × 6 namespaces
- **SDKs**: Python, JavaScript, Go clients per domain · CLI per domain
- **Infra**: Kubernetes manifests + Terraform modules per service, Docker Compose
- **Docs**: API reference + OpenAPI per domain, 40 ADRs, 40 runbooks, 60 guides

## Payments integrity
Every checkout writes balanced double-entry ledger rows (customer receivable = marketplace revenue + tax payable) — the same principle as PayLedger.

## Tests
```bash
python3 -m pytest tests/ -q   # 108 backend domain tests
```

## License
All Rights Reserved © Ahmed Farag — ahmed.u.farag@gmail.com
