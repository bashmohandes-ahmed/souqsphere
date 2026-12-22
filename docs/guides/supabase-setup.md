# SouqSphere × Supabase setup (5 minutes)

The storefront already works in **demo mode** (accounts, merchant stores and
published products are kept in the browser). To make accounts and listings
real and shared by every visitor, connect a Supabase project:

1. Go to https://supabase.com/dashboard and create a project (free tier is fine).
2. Open **SQL Editor**, paste all of [`supabase/schema.sql`](../../supabase/schema.sql), and run it.
   This creates `profiles`, `stores`, `merchant_products`, the
   `storefront_products` view, and Row Level Security policies so every
   merchant can only create/edit/delete **their own** store and products,
   while shoppers can read active listings with the merchant + store name.
3. Open **Project Settings → API** and copy the **Project URL** and the
   **anon public** key.
4. Paste them into `frontend/supabase-config.js`:
   ```js
   window.SOUQ_SUPABASE = { url: "https://YOUR-REF.supabase.co", anonKey: "eyJ..." };
   ```
   The anon key is safe in the browser — RLS protects the data. Never ship
   the `service_role` key.
5. Optional: **Authentication → Providers → Email** — turn off "Confirm email"
   if you want merchants to publish immediately after registering.
6. Commit and push; GitHub Pages serves the live store.

## How it behaves
- **Sign up / sign in / sign out**: Supabase Auth (`frontend/auth.js`).
- **Merchant registration**: name + email + password + **store name** → a row
  in `stores` owned by that user (one store per merchant, store names unique).
- **Publishing**: Seller Central inserts into `merchant_products` with
  `owner_id = auth.uid()`; the RLS insert policy also requires the store to
  belong to the same user, so nobody can publish into another merchant's store.
- **Product cards** show "Sold by {merchant} · Store: {store}" for merchant
  listings, and the seed catalog shows its seller store.
- **Isolation**: update/delete policies use `auth.uid() = owner_id`; a merchant
  cannot see another merchant's drafts or touch their rows.
