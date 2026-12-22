# 🛒 SouqSphere — Everything You Love, Delivered

> **A full-stack, Amazon-scale e-commerce marketplace** — catalog, search, cart, checkout, orders, a double-entry payments ledger, merchant stores, reviews, recommendations, and an admin console — backed by a real relational database, in **5,510 files**.

[![Live Demo](https://img.shields.io/badge/▶_Live_Demo-Open_Store-7c3aed?style=for-the-badge)](https://bashmohandes-ahmed.github.io/souqsphere/)
[![Files](https://img.shields.io/badge/files-5%2C510-f08804?style=for-the-badge)](#repository-structure)
[![Products](https://img.shields.io/badge/products-1%2C500-007185?style=for-the-badge)](#catalog--data)
[![Tests](https://img.shields.io/badge/tests-108_passing-2ea44f?style=for-the-badge)](#tests)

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

A premium violet / teal / coral storefront — deliberately its own identity, not a copy of any existing marketplace:

- **Header** — deep-violet bar with the SouqSphere logo, *Deliver to Cairo, Egypt*, a category-scoped search box ("Search 1,500 products, 40 categories…"), account, orders, and cart icons. **Every icon and button navigates to its page** — product, category, deals, best sellers, search results, merchant store, cart, checkout, orders, account, Seller Central, admin, Prime, and delivery. There are no dead links.
- **Hero** — teal-to-violet gradient, *"Everything you love. Delivered tomorrow."*, an orange **Shop today's deals** call-to-action, and live stats (1,500 products · 250 sellers · 40 categories · 4.8★).
- **Deal of the Day** — red/orange card with a live countdown timer.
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
