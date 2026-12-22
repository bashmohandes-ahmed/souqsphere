# 🛒 SouqSphere — Everything You Love, Delivered

> **A full-stack, Amazon-scale e-commerce marketplace** — catalog, search, cart, checkout, orders, a double-entry payments ledger, merchant stores, reviews, recommendations, and an admin console — backed by a real relational database, in **5,510 files**.

[![Live Demo](https://img.shields.io/badge/▶_Live_Demo-Open_Store-7c3aed?style=for-the-badge)](https://bashmohandes-ahmed.github.io/souqsphere/)
[![Files](https://img.shields.io/badge/files-5%2C510-f08804?style=for-the-badge)](#repository-structure)
[![Products](https://img.shields.io/badge/products-1%2C500-007185?style=for-the-badge)](#catalog--data)
[![Tests](https://img.shields.io/badge/tests-108_passing-2ea44f?style=for-the-badge)](#tests)


> **Note on product & merchant data:** The products, prices, merchants and stores shown in the live demo are **seeded sample data** for demonstration. The site is not yet connected to a live production database or real merchant inventory, so listings cannot be purchased for real yet. Connecting Supabase (see below) or deploying the API + Postgres stack switches it to live data.

**Live demo:** https://bashmohandes-ahmed.github.io/souqsphere/
**Author:** Ahmed Farag — ahmed.u.farag@gmail.com · [Portfolio](https://bashmohandes-ahmedgithubio.vercel.app) · [GitHub](https://github.com/bashmohandes-ahmed)

---

## Table of Contents

- [What the storefront looks like](#what-the-storefront-looks-like)
- [Features](#features)
- [Accounts, Merchants & Stores](#accounts-merchants--stores)
- [Optional Supabase Backend](#optional-supabase-backend)
- [Architecture](#architecture)
- [Database](#database)
- [Catalog & Data](#catalog--data)
- [Payments Integrity — Double-Entry Ledger](#payments-integrity--double-entry-ledger)
- [Repository Structure](#repository-structure)
- [Run It](#run-it)
- [API](#api)
- [Tests](#tests)
- [Deployment](#deployment)
- [Roadmap](#roadmap)
- [License](#license)

---

## What the Storefront Looks Like

A restrained, conventional e-commerce storefront — flat colours, Arial typography, white cards on a light-grey page, no gradients or glass effects:

- **Header** — dark navy bar with the SouqSphere logo, *Deliver to Cairo, Egypt*, a category-scoped search box ("Search 1,500 products, 40 categories…"), account, orders, and cart icons. **Every icon and button navigates to its page** — product, category, deals, best sellers, search results, merchant store, cart, checkout, orders, account, Seller Central, admin, Prime, and delivery. There are no dead links.
- **Hero** — plain white banner, *"Everything you love. Delivered tomorrow."*, a yellow **Shop today's deals** button, and store stats (240 products · 40 stores · 40 categories · 4.8★).
- **Deal of the Day** — compact white card with a red price and a live countdown timer.
- **Product grid** — "Recommended for you" with discount badges, star ratings, prices, Prime-style delivery badges, **Add to Cart** / **Buy Now**, and on every card: **"Sold by {merchant} · Store: {store}"**.
- **Cart drawer & checkout** — sliding cart, quantity controls, secure checkout form, order confirmation, and order tracking.
- **Seller Central & Admin Central** — merchant publishing dashboard and marketplace administration views.

> The design was verified visually on the live site after publishing; click behaviour is covered by an automated click test (28 clicks/pages — see [Tests](#tests)).

---

## Features

### Shopping
- 🔎 **Search & discovery** — category-scoped search, filters, sorting, best-sellers and deals pages
- 🛍️ **Catalog** — 1,500 products across 40 categories and 80 brands, with 800 detailed spec sheets
- 🛒 **Cart & checkout** — persistent cart, secure checkout, order confirmation
- 📦 **Orders & delivery** — order history, shipment tracking (120 seeded shipments), returns
- ⭐ **Reviews & ratings** — 600 seeded reviews, rating aggregation per product and seller
- 🎯 **Recommendations** — personalised "Recommended for you" from catalog signals
- 🎟️ **Coupons, gift cards, loyalty, subscriptions** — dedicated domain services for each
- ❤️ **Wishlist** and saved addresses

### Selling
- 🏪 **Merchant registration** — sign up as a merchant with your **store name**
- 📤 **Publish your own products** from Seller Central — title, price, category, stock, description
- 🏷️ **Your name on your goods** — every product card shows the merchant name and store name
- 🔒 **Merchant isolation** — each merchant sees and edits only their own store and listings
- 📊 **Seller analytics**, inventory, pricing, invoices, and dispute handling domains

### Platform
- 👤 **Auth** — sign up / sign in / sign out (works with no backend in demo mode; optional Supabase — see below)
- 🛡️ **Fraud, compliance, tax, pricing** domain services
- 📣 **Notifications, ads, media, support** domains
- 🌍 **50 locales × 6 namespaces** of frontend translations
- 🧩 **120 frontend components, 20 pages**
- 📚 **SDKs in Python, JavaScript, and Go** per domain, plus a **CLI per domain**

---

## Accounts, Merchants & Stores

SouqSphere runs **out of the box with no backend and no Supabase** — this is the mode the live demo uses:

1. **Create an account** — sign up, sign in, and sign out from the header account menu. Accounts persist in the browser (`localStorage`) in demo mode.
2. **Register as a merchant** — choose *Sell on SouqSphere*, enter your **store name**, and you get a Seller Central dashboard.
3. **Publish products** — add your goods from Seller Central; they appear in the catalog immediately.
4. **Your identity travels with your products** — every listing you publish shows **"Sold by {your name} · Store: {your store}"**, and clicking it opens your store page with only your products.
5. **Isolation** — merchants can edit and delete only their own listings; one merchant can never publish into another merchant's store.

This makes the demo fully explorable: register a store, publish a product, and see it in the grid with your store's name on it — no server, no keys, no setup.

## Optional Supabase Backend

When you want real multi-user accounts shared across visitors, SouqSphere can switch to [Supabase](https://supabase.com) Auth + Postgres with Row Level Security:

1. Create a free Supabase project.
2. Run [`supabase/schema.sql`](supabase/schema.sql) in the SQL Editor — it creates the merchant/store/product tables and **RLS policies** that isolate each merchant to their own store and listings (a merchant can update/delete only their own products; nobody can publish into someone else's store).
3. Put your Project URL and anon key in [`frontend/supabase-config.js`](frontend/supabase-config.js).

Full walkthrough: [`docs/guides/supabase-setup.md`](docs/guides/supabase-setup.md). With no keys configured, the storefront automatically stays in demo mode — nothing breaks.

---

## Architecture

SouqSphere is organised as **36 domain services**, each a self-contained module with the same internal shape — `models / repository / service / api / validation / events / README` — so any domain can be read, tested, or extracted into a microservice independently:

| Area | Domains |
|---|---|
| Identity | `auth`, `users`, `addresses` |
| Commerce | `catalog`, `search`, `cart`, `checkout`, `orders`, `payments`, `ledger`, `invoices`, `refunds`, `returns` |
| Marketplace | `sellers`, `reviews`, `recommendations`, `inventory`, `pricing`, `coupons`, `giftcards`, `loyalty`, `subscriptions`, `ads` |
| Fulfilment | `shipping`, `delivery`, `warehouses` |
| Trust & ops | `fraud`, `compliance`, `tax`, `disputes`, `support`, `notifications`, `media`, `analytics`, `admin`, `wishlist` |

```mermaid
flowchart LR
    UI[Storefront<br/>index.html + frontend/] --> API[Backend API<br/>backend/app.py]
    UI -. demo mode .-> LS[(Browser localStorage<br/>accounts · merchants · cart)]
    UI -. optional .-> SB[(Supabase Auth + Postgres<br/>RLS merchant isolation)]
    API --> DB[(Postgres 16 / SQLite<br/>50 tables)]
    API --> LEDGER[Double-entry ledger<br/>balanced postings]
    API --> CACHE[(Redis cache)]
    SDK[SDKs: Python · JS · Go] --> API
    CLI[CLI per domain] --> API
```

**Design principles**
- **Real structure, no padding** — every file is working code, real data, a test, or real documentation.
- **Money is never a float and never unbalanced** — checkout writes double-entry ledger postings (below).
- **Demo-first, production-ready** — the storefront works standalone; the API, database, Docker, Kubernetes, and Terraform layers are there when you deploy it for real.

## Database

- **Postgres schema** — [`db/schema.sql`](db/schema.sql): **50 tables** with indexes (users, merchants, stores, products, categories, brands, cart, orders, order items, payments, ledger entries, reviews, shipments, returns, coupons, …).
- **SQLite schema** — [`db/schema.sqlite.sql`](db/schema.sqlite.sql) for zero-dependency local runs.
- **50 migrations** and **50 seed files** under `db/`, applied in order.
- **Docker Compose** brings up Postgres 16 + Redis + API with the schema auto-loaded.
- The Python API auto-seeds **1,500 products** into SQLite on first run, so `python3 backend/app.py` gives you a populated store immediately.

---

## Catalog & Data

Seed data is real, structured, and browsable in [`data/`](data/):

| Dataset | Count |
|---|---:|
| Products (one JSON file each) | 1,500 |
| Product spec sheets | 800 |
| Categories | 40 |
| Brands | 80 |
| Sellers / merchants | 250 |
| Reviews | 600 |
| Orders | 220 |
| Shipments | 120 |

## Visa Checkout (demo) — Stripe-ready

Checkout defaults to **Visa** (cash on delivery and wallet also offered) with
a branded card form: Luhn checksum, Visa brand detection, future-expiry and
3-digit CVV validation, auto-formatting, and inline errors
([`frontend/visa.js`](frontend/visa.js), tested in
[`tests/test_visa.js`](tests/test_visa.js)). Authorization is simulated and
labelled **"DEMO — no real charge"** — test with `4242 4242 4242 4242`; only
`Visa •••• last4` is stored on the order, never the full number. Production
swaps in Stripe Elements + PaymentIntents + webhooks:
[`docs/guides/stripe-visa-setup.md`](docs/guides/stripe-visa-setup.md).

## Payments Integrity — Double-Entry Ledger

Every checkout writes **balanced double-entry ledger rows** — customer receivable = marketplace revenue + tax payable — verified in tests (`debit == credit`). This is the same accounting principle behind Ahmed's [PayLedger](https://github.com/bashmohandes-ahmed/payledger) Go payment-ledger engine: money movements are append-only, balanced, and auditable, never a mutable balance field.

## Repository Structure

```
souqsphere/
├── index.html              # Live storefront (GitHub Pages entry)
├── frontend/               # Components (120), pages (20), locales (50×6),
│                           # auth.js, sellers.js, supabase-config.js, styles
├── backend/
│   ├── app.py              # Stdlib API server (SQLite, auto-seed, :8080)
│   └── domains/            # 36 domain services
├── db/                     # Postgres + SQLite schemas, 50 migrations, 50 seeds
├── supabase/schema.sql     # Optional Supabase tables + RLS policies
├── data/                   # 1,500 products, specs, sellers, reviews, orders…
├── sdk/                    # Python / JavaScript / Go clients per domain
├── cli/                    # CLI per domain
├── infra/                  # Kubernetes manifests + Terraform per service
├── docs/                   # API reference, OpenAPI, 40 ADRs, 40 runbooks, 60 guides
├── templates/              # 40 email templates
├── config/                 # Per-country configuration (60 countries)
├── tests/                  # 108 backend tests + click test
├── Dockerfile
└── docker-compose.yml      # Postgres 16 + Redis + API
```

**5,510 files** in total.

---

## Run It

### Just the storefront (no setup)
Open the [live demo](https://bashmohandes-ahmed.github.io/souqsphere/) — or serve the folder locally:

```bash
python3 -m http.server 8000
# → http://localhost:8000
```

Search, filters, cart, checkout, orders, merchant registration, product publishing, and admin all work in the browser in demo mode.

### API + database (SQLite, zero dependencies)
```bash
python3 backend/app.py        # auto-seeds 1,500 products, listens on :8080
curl "localhost:8080/api/products?q=headphones"
curl -X POST localhost:8080/api/checkout \
  -d '{"items":[{"product_id":"p0001","qty":2}]}'
```

### Full stack (Postgres + Redis + API)
```bash
docker compose up             # Postgres 16 + Redis 7 + API on :8080
```

### Optional: real multi-user accounts with Supabase
See [Optional Supabase Backend](#optional-supabase-backend) and [`docs/guides/supabase-setup.md`](docs/guides/supabase-setup.md).

## API

Representative endpoints (full reference + OpenAPI per domain in [`docs/api/`](docs/api/) and [`docs/openapi/`](docs/openapi/)):

| Method | Endpoint | Purpose |
|---|---|---|
| `GET` | `/api/products?q=&category=` | Search / filter the catalog |
| `GET` | `/api/products/{id}` | Product detail + spec sheet |
| `GET` | `/api/recommendations` | Personalised recommendations |
| `POST` | `/api/checkout` | Place an order; writes balanced ledger postings |
| `GET` | `/api/orders` | Order history & tracking |

---

## Tests

```bash
python3 -m pytest tests/ -q     # 108 backend domain tests
node tests/click_test.js        # 28 storefront clicks/pages, incl. merchant
                                # registration → publish → product shows store name
```

- **108/108 backend tests passing** — domain services, checkout, and ledger balance (`debit == credit`) verified by actually running them.
- **Click test** — every icon/button navigates to its page; merchant sign-up, publishing, and store-name display covered end to end.
- **Supabase merchant tests** — RLS isolation expectations covered in `tests/test_supabase_merchants.py`.

## Deployment

- **Storefront** — GitHub Pages from `main` / root: https://bashmohandes-ahmed.github.io/souqsphere/
- **API + DB** — `docker compose up` anywhere Docker runs; Kubernetes manifests and Terraform modules per service live in [`infra/`](infra/).
- **Docs & decisions** — 40 ADRs in [`docs/adr/`](docs/adr/), 40 runbooks in [`docs/runbooks/`](docs/runbooks/), 60 guides in [`docs/guides/`](docs/guides/).

## Roadmap

- [ ] Hosted API deployment with the Postgres schema (storefront already live)
- [ ] Live Stripe keys behind the Visa checkout (demo authorization today; integration guide in `docs/guides/stripe-visa-setup.md`)
- [ ] Merchant payouts and settlement reports
- [ ] Image uploads for merchant products
- [ ] Full-text search service extraction from the `search` domain

## Author

**Ahmed Farag** — Computer & Telecommunication Engineering student, Mansoura National University (2029). Go · Python · C++ · Cloud · AI.
[Portfolio](https://bashmohandes-ahmedgithubio.vercel.app) · [GitHub](https://github.com/bashmohandes-ahmed) · [LinkedIn](https://www.linkedin.com/in/ahmed-f-208266329/) · ahmed.u.farag@gmail.com

## License

**All Rights Reserved © Ahmed Farag.** No use, copying, modification, distribution, or commercial use without written permission. For licensing enquiries: ahmed.u.farag@gmail.com

## Real product images
All 240 seeded products carry a real product photo (`image` field in `data/real-products.json`, mirrored in `frontend/data.js`), shown on product cards, category tiles and product pages with lazy loading. Images are stable public URLs verified to load (228 unique product photos; the remaining products reuse a verified photo from their category). Offers/deals cards use a compact layout.
