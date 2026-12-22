-- SouqSphere on Supabase: Auth + merchant stores + merchant products.
-- Run once in Supabase Dashboard -> SQL Editor (see docs/guides/supabase-setup.md).
create extension if not exists pgcrypto;

create table if not exists public.profiles (
  id uuid primary key references auth.users(id) on delete cascade,
  email text not null,
  display_name text not null default '',
  role text not null default 'customer' check (role in ('customer','merchant')),
  created_at timestamptz not null default now()
);

create table if not exists public.stores (
  id uuid primary key default gen_random_uuid(),
  owner_id uuid not null unique references auth.users(id) on delete cascade,
  merchant_name text not null,
  store_name text not null unique,
  city text default '',
  description text default '',
  created_at timestamptz not null default now()
);

create table if not exists public.merchant_products (
  id uuid primary key default gen_random_uuid(),
  store_id uuid not null references public.stores(id) on delete cascade,
  owner_id uuid not null references auth.users(id) on delete cascade,
  name text not null,
  description text default '',
  category text not null default 'general',
  emoji text not null default '🛍️',
  price numeric(12,2) not null check (price > 0),
  list_price numeric(12,2) check (list_price is null or list_price >= price),
  stock integer not null default 0 check (stock >= 0),
  status text not null default 'active' check (status in ('draft','active','paused')),
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);
create index if not exists merchant_products_store_idx on public.merchant_products(store_id);
create index if not exists merchant_products_owner_idx on public.merchant_products(owner_id);
create index if not exists merchant_products_status_idx on public.merchant_products(status);

-- Public view: product + merchant name + store name for product cards.
create or replace view public.storefront_products as
select p.id, p.name, p.description, p.category, p.emoji, p.price, p.list_price,
       p.stock, p.status, p.created_at, s.store_name, s.merchant_name, s.city as store_city
from public.merchant_products p join public.stores s on s.id = p.store_id
where p.status = 'active';

-- New auth user -> profile row (metadata: display_name, role).
create or replace function public.handle_new_user() returns trigger
language plpgsql security definer set search_path = public as $$
begin
  insert into public.profiles (id, email, display_name, role)
  values (new.id, new.email,
          coalesce(new.raw_user_meta_data->>'display_name',''),
          case when new.raw_user_meta_data->>'role' = 'merchant' then 'merchant' else 'customer' end)
  on conflict (id) do nothing;
  return new;
end $$;
drop trigger if exists on_auth_user_created on auth.users;
create trigger on_auth_user_created after insert on auth.users
  for each row execute function public.handle_new_user();

alter table public.profiles enable row level security;
alter table public.stores enable row level security;
alter table public.merchant_products enable row level security;

-- Profiles: only your own row.
drop policy if exists profiles_select_own on public.profiles;
create policy profiles_select_own on public.profiles for select using (auth.uid() = id);
drop policy if exists profiles_update_own on public.profiles;
create policy profiles_update_own on public.profiles for update using (auth.uid() = id) with check (auth.uid() = id);
drop policy if exists profiles_insert_own on public.profiles;
create policy profiles_insert_own on public.profiles for insert with check (auth.uid() = id);

-- Stores: everyone can see storefronts; a merchant manages only their own store.
drop policy if exists stores_public_read on public.stores;
create policy stores_public_read on public.stores for select using (true);
drop policy if exists stores_insert_own on public.stores;
create policy stores_insert_own on public.stores for insert with check (auth.uid() = owner_id);
drop policy if exists stores_update_own on public.stores;
create policy stores_update_own on public.stores for update using (auth.uid() = owner_id) with check (auth.uid() = owner_id);
drop policy if exists stores_delete_own on public.stores;
create policy stores_delete_own on public.stores for delete using (auth.uid() = owner_id);

-- Products: public sees active listings; each merchant is isolated to their own rows.
drop policy if exists products_public_read_active on public.merchant_products;
create policy products_public_read_active on public.merchant_products for select
  using (status = 'active' or auth.uid() = owner_id);
drop policy if exists products_insert_own on public.merchant_products;
create policy products_insert_own on public.merchant_products for insert
  with check (auth.uid() = owner_id and exists (
    select 1 from public.stores s where s.id = store_id and s.owner_id = auth.uid()));
drop policy if exists products_update_own on public.merchant_products;
create policy products_update_own on public.merchant_products for update
  using (auth.uid() = owner_id) with check (auth.uid() = owner_id);
drop policy if exists products_delete_own on public.merchant_products;
create policy products_delete_own on public.merchant_products for delete using (auth.uid() = owner_id);
