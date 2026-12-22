/* SouqSphere auth + merchant layer.
   With Supabase keys in supabase-config.js it uses Supabase Auth + Postgres
   (RLS isolates every merchant). Without keys it falls back to a demo mode
   in localStorage with the same API and the same isolation rules, so the
   storefront, merchant registration and publishing all work out of the box. */
(function (global) {
  'use strict';
  var LS_USERS = 'ss_demo_users', LS_SESSION = 'ss_demo_session', LS_PRODUCTS = 'ss_merchant_products';

  function uid(p) { return p + Date.now().toString(36) + Math.random().toString(36).slice(2, 8); }
  function normEmail(e) { return String(e || '').trim().toLowerCase(); }
  function hash(s) { // demo-only obfuscation; real auth is Supabase
    var h = 5381; for (var i = 0; i < s.length; i++) h = ((h << 5) + h + s.charCodeAt(i)) >>> 0;
    return 'd' + h.toString(16);
  }
  function read(storage, key, fallback) {
    try { return JSON.parse(storage.getItem(key)) || fallback; } catch (e) { return fallback; }
  }
  function write(storage, key, value) { storage.setItem(key, JSON.stringify(value)); }

  /* ---------- demo backend (same rules as the RLS policies) ---------- */
  function createDemoBackend(storage) {
    function users() { return read(storage, LS_USERS, []); }
    function products() { return read(storage, LS_PRODUCTS, []); }
    function sessionUser() {
      var id = storage.getItem(LS_SESSION);
      return users().filter(function (u) { return u.id === id; })[0] || null;
    }
    function publicUser(u) {
      return u && { id: u.id, email: u.email, displayName: u.displayName, role: u.role,
                    storeName: u.storeName || '', merchantName: u.merchantName || u.displayName };
    }
    return {
      mode: 'demo',
      signUp: function (o) {
        var email = normEmail(o.email);
        if (!email || !o.password || o.password.length < 6) throw new Error('Enter an email and a password of 6+ characters.');
        if (users().some(function (u) { return u.email === email; })) throw new Error('This email already has an account. Sign in instead.');
        var role = o.role === 'merchant' ? 'merchant' : 'customer';
        if (role === 'merchant' && !String(o.storeName || '').trim()) throw new Error('Merchants must choose a store name.');
        if (role === 'merchant' && users().some(function (u) {
          return (u.storeName || '').toLowerCase() === String(o.storeName).trim().toLowerCase();
        })) throw new Error('That store name is already taken.');
        var u = { id: uid('u_'), email: email, pass: hash(o.password), displayName: o.displayName || email.split('@')[0],
                  role: role, storeName: role === 'merchant' ? String(o.storeName).trim() : '',
                  merchantName: o.displayName || email.split('@')[0] };
        var all = users(); all.push(u); write(storage, LS_USERS, all);
        storage.setItem(LS_SESSION, u.id);
        return Promise.resolve(publicUser(u));
      },
      signIn: function (o) {
        var u = users().filter(function (x) { return x.email === normEmail(o.email); })[0];
        if (!u || u.pass !== hash(o.password || '')) throw new Error('Wrong email or password.');
        storage.setItem(LS_SESSION, u.id);
        return Promise.resolve(publicUser(u));
      },
      signOut: function () { storage.removeItem(LS_SESSION); return Promise.resolve(); },
      currentUser: function () { return Promise.resolve(publicUser(sessionUser())); },
      publishProduct: function (o) {
        var u = sessionUser();
        if (!u) throw new Error('Sign in first.');
        if (u.role !== 'merchant') throw new Error('Only merchant accounts can publish products. Register as a merchant.');
        if (!String(o.name || '').trim() || !(Number(o.price) > 0)) throw new Error('Product needs a name and a price above 0.');
        var p = { id: uid('mp_'), ownerId: u.id, name: String(o.name).trim(), description: o.description || '',
                  category: o.category || 'general', emoji: o.emoji || '🛍️', price: Number(o.price),
                  list_price: Number(o.listPrice) > Number(o.price) ? Number(o.listPrice) : Math.round(Number(o.price) * 1.4 * 100) / 100,
                  stock: Math.max(0, parseInt(o.stock, 10) || 0), rating: 5, reviews: 0, prime: false,
                  brand: u.storeName, merchantName: u.merchantName, storeName: u.storeName, status: 'active' };
        var all = products(); all.unshift(p); write(storage, LS_PRODUCTS, all);
        return Promise.resolve(p);
      },
      myProducts: function () {
        var u = sessionUser();
        return Promise.resolve(u ? products().filter(function (p) { return p.ownerId === u.id; }) : []);
      },
      deleteProduct: function (id) {
        var u = sessionUser();
        write(storage, LS_PRODUCTS, products().filter(function (p) { return !(p.id === id && u && p.ownerId === u.id); }));
        return Promise.resolve();
      },
      storefrontProducts: function () {
        return Promise.resolve(products().filter(function (p) { return p.status === 'active'; }));
      }
    };
  }

  /* ---------- Supabase backend ---------- */
  function createSupabaseBackend(cfg) {
    var client = null;
    function load() {
      if (client) return Promise.resolve(client);
      return import('https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2/+esm').then(function (m) {
        client = m.createClient(cfg.url, cfg.anonKey);
        return client;
      });
    }
    function toUser(user, profile, store) {
      if (!user) return null;
      return { id: user.id, email: user.email,
               displayName: (profile && profile.display_name) || (user.user_metadata || {}).display_name || user.email.split('@')[0],
               role: (profile && profile.role) || (user.user_metadata || {}).role || 'customer',
               storeName: store ? store.store_name : '', merchantName: store ? store.merchant_name : '' };
    }
    function enrich(sb, user) {
      if (!user) return Promise.resolve(null);
      return Promise.all([
        sb.from('profiles').select('*').eq('id', user.id).maybeSingle(),
        sb.from('stores').select('*').eq('owner_id', user.id).maybeSingle()
      ]).then(function (r) { return toUser(user, r[0].data, r[1].data); });
    }
    return {
      mode: 'supabase',
      signUp: function (o) {
        return load().then(function (sb) {
          return sb.auth.signUp({ email: normEmail(o.email), password: o.password,
            options: { data: { display_name: o.displayName || '', role: o.role || 'customer' } } })
          .then(function (r) {
            if (r.error) throw r.error;
            var user = r.data.user;
            if (!user) throw new Error('Check your email to confirm your account, then sign in.');
            if (o.role !== 'merchant') return enrich(sb, user);
            // Merchant: create the store row (RLS: owner_id must be auth.uid()).
            return sb.from('stores').insert({ owner_id: user.id, merchant_name: o.displayName || o.storeName,
              store_name: String(o.storeName).trim(), city: o.city || '' }).select().single()
              .then(function (s) { if (s.error) throw s.error; return enrich(sb, user); });
          });
        });
      },
      signIn: function (o) {
        return load().then(function (sb) {
          return sb.auth.signInWithPassword({ email: normEmail(o.email), password: o.password })
            .then(function (r) { if (r.error) throw r.error; return enrich(sb, r.data.user); });
        });
      },
      signOut: function () { return load().then(function (sb) { return sb.auth.signOut(); }); },
      currentUser: function () {
        return load().then(function (sb) {
          return sb.auth.getUser().then(function (r) { return enrich(sb, r.data && r.data.user); });
        });
      },
      publishProduct: function (o) {
        return load().then(function (sb) {
          return sb.auth.getUser().then(function (r) {
            var user = r.data && r.data.user;
            if (!user) throw new Error('Sign in first.');
            return sb.from('stores').select('*').eq('owner_id', user.id).single().then(function (s) {
              if (s.error || !s.data) throw new Error('Only merchant accounts can publish products. Register as a merchant.');
              return sb.from('merchant_products').insert({ store_id: s.data.id, owner_id: user.id,
                name: String(o.name).trim(), description: o.description || '', category: o.category || 'general',
                emoji: o.emoji || '🛍️', price: Number(o.price),
                list_price: Number(o.listPrice) > Number(o.price) ? Number(o.listPrice) : null,
                stock: Math.max(0, parseInt(o.stock, 10) || 0) }).select().single()
                .then(function (p) { if (p.error) throw p.error; return p.data; });
            });
          });
        });
      },
      myProducts: function () {
        return load().then(function (sb) {
          return sb.auth.getUser().then(function (r) {
            var user = r.data && r.data.user;
            if (!user) return [];
            return sb.from('merchant_products').select('*').eq('owner_id', user.id)
              .order('created_at', { ascending: false }).then(function (p) { return p.data || []; });
          });
        });
      },
      deleteProduct: function (id) {
        return load().then(function (sb) { return sb.from('merchant_products').delete().eq('id', id); });
      },
      storefrontProducts: function () {
        return load().then(function (sb) {
          return sb.from('storefront_products').select('*').order('created_at', { ascending: false })
            .then(function (p) {
              return (p.data || []).map(function (x) {
                return { id: x.id, name: x.name, description: x.description, category: x.category, emoji: x.emoji,
                         price: Number(x.price), list_price: Number(x.list_price || x.price * 1.4), stock: x.stock,
                         rating: 5, reviews: 0, prime: false, brand: x.store_name,
                         merchantName: x.merchant_name, storeName: x.store_name, status: x.status };
              });
            });
        });
      }
    };
  }

  var cfg = global.SOUQ_SUPABASE || {};
  var backend = (cfg.url && cfg.anonKey)
    ? createSupabaseBackend(cfg)
    : createDemoBackend(global.localStorage || { getItem: function () { return null; }, setItem: function () {}, removeItem: function () {} });

  global.SouqAuth = backend;
  if (typeof module !== 'undefined' && module.exports) {
    module.exports = { createDemoBackend: createDemoBackend, createSupabaseBackend: createSupabaseBackend };
  }
})(typeof window !== 'undefined' ? window : globalThis);
