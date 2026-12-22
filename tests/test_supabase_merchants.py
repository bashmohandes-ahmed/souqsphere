"""Supabase auth + merchant isolation: schema/RLS, config, UI hooks, demo logic."""
import json
import pathlib
import subprocess

ROOT = pathlib.Path(__file__).resolve().parents[1]


def read(rel):
    return (ROOT / rel).read_text(encoding="utf-8")


def test_schema_has_tables_view_and_rls():
    sql = read("supabase/schema.sql").lower()
    for needle in [
        "create table if not exists public.profiles",
        "create table if not exists public.stores",
        "create table if not exists public.merchant_products",
        "store_name text not null unique",
        "create or replace view public.storefront_products",
        "s.merchant_name",
        "alter table public.stores enable row level security",
        "alter table public.merchant_products enable row level security",
        "auth.uid() = owner_id",
        "handle_new_user",
    ]:
        assert needle in sql, needle
    # insert policy must also prove the store belongs to the caller
    assert "s.owner_id = auth.uid()" in sql


def test_config_is_placeholder_only():
    cfg = read("frontend/supabase-config.js")
    assert "SOUQ_SUPABASE" in cfg and 'url: ""' in cfg and 'anonKey: ""' in cfg
    assert "service_role" not in cfg


def test_storefront_wires_auth_and_seller_names():
    html = read("index.html")
    for needle in ["frontend/supabase-config.js", "frontend/auth.js", "frontend/sellers.js",
                   "openAuth('merchant')", "Seller Central", "Sold by", "signOut",
                   "publishProduct", "storeName"]:
        assert needle in html, needle
    sellers = json.loads(read("frontend/sellers.js").split("=", 1)[1].rstrip(";\n"))
    assert len(sellers) == 250 and all(v["store"] for v in sellers.values())


def test_demo_backend_merchant_isolation():
    script = r"""
const {createDemoBackend} = require('./frontend/auth.js');
const mem = {}; const storage = {getItem:k=>mem[k]??null,setItem:(k,v)=>mem[k]=v,removeItem:k=>delete mem[k]};
(async () => {
  const a = createDemoBackend(storage);
  const m1 = await a.signUp({email:'m1@x.com',password:'secret1',displayName:'Mona',role:'merchant',storeName:'Mona Store'});
  const p = await a.publishProduct({name:'Lamp',price:25,stock:3,category:'home'});
  if (p.merchantName !== 'Mona' || p.storeName !== 'Mona Store') throw new Error('seller names missing');
  await a.signOut();
  if (await a.currentUser()) throw new Error('still signed in');
  const m2 = await a.signUp({email:'m2@x.com',password:'secret2',displayName:'Omar',role:'merchant',storeName:'Omar Shop'});
  if ((await a.myProducts()).length !== 0) throw new Error('merchant isolation broken');
  await a.deleteProduct(p.id); // must not delete another merchant's product
  if ((await a.storefrontProducts()).length !== 1) throw new Error('cross-merchant delete worked');
  await a.signOut();
  await a.signIn({email:'m1@x.com',password:'secret1'});
  if ((await a.myProducts()).length !== 1) throw new Error('owner lost product');
  let dup = false;
  try { await a.signUp({email:'m3@x.com',password:'secret3',role:'merchant',storeName:'mona store'}); }
  catch (e) { dup = true; }
  if (!dup) throw new Error('duplicate store name allowed');
  console.log('demo merchant isolation OK');
})().catch(e => { console.error(e); process.exit(1); });
"""
    r = subprocess.run(["node", "-e", script], cwd=ROOT, capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    assert "OK" in r.stdout


def test_no_dead_clicks_and_pages_exist():
    html = read("index.html")
    assert 'href="#"' not in html, "dead # links remain"
    for route in ["#/product/", "#/category/", "#/categories", "#/cart", "#/checkout",
                  "#/orders", "#/merchant", "#/admin", "#/store/", "#/deals", "#/account"]:
        assert route in html, route
    # premium distinct palette (violet/teal/coral), not the old Amazon navy/orange
    assert "--violet:#5b2ee5" in html and "--teal:#00c2a8" in html
    assert "#131921" not in html.split("</style>")[0].replace("#17112b", "")


def test_click_simulation():
    r = subprocess.run(["node", "tests/click_test.js"], cwd=ROOT, capture_output=True, text=True)
    assert r.returncode == 0, r.stderr + r.stdout
    assert "ALL CLICK TESTS PASSED" in r.stdout
