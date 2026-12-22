/* Headless click test: loads the real storefront scripts in a DOM stub and
   simulates the clicks Ahmed reported broken — icons, nav, cards, pages. */
const fs = require('fs'), vm = require('vm'), path = require('path');
const ROOT = path.join(__dirname, '..');
const html = fs.readFileSync(path.join(ROOT, 'index.html'), 'utf8');

function makeEl(id) {
  return { id, innerHTML: '', textContent: '', value: '', style: {},
    classList: { _s: new Set(), add(c){this._s.add(c)}, remove(c){this._s.delete(c)},
                 toggle(c){this._s.has(c)?this._s.delete(c):this._s.add(c)}, contains(c){return this._s.has(c)} },
    scrollIntoView(){}, addEventListener(){}, onclick: null, onchange: null, oninput: null };
}
const els = {};
const listeners = {};
const storage = { _d:{}, getItem(k){return this._d[k] ?? null}, setItem(k,v){this._d[k]=String(v)}, removeItem(k){delete this._d[k]} };
const sandbox = {
  console, setInterval: () => 0, setTimeout, clearTimeout, encodeURIComponent, decodeURIComponent,
  localStorage: storage,
  location: { hash: '#/' },
  document: {
    getElementById(id){ return els[id] || (els[id] = makeEl(id)); },
    querySelector(){ return makeEl('hero'); },
  },
};
sandbox.window = sandbox; sandbox.globalThis = sandbox;
sandbox.addEventListener = (ev, fn) => { listeners[ev] = fn; };
sandbox.scrollTo = () => {};
vm.createContext(sandbox);

for (const f of ['frontend/data.js', 'frontend/sellers.js', 'frontend/supabase-config.js', 'frontend/auth.js', 'frontend/visa.js']) {
  vm.runInContext(fs.readFileSync(path.join(ROOT, f), 'utf8'), sandbox, { filename: f });
}
const inline = [...html.matchAll(/<script>([\s\S]*?)<\/script>/g)].pop()[1];
vm.runInContext(inline, sandbox, { filename: 'index-inline.js' });

const assert = (cond, msg) => { if (!cond) throw new Error('FAIL: ' + msg); console.log('ok -', msg); };
const page = () => els.pageView.innerHTML;
function click(route, expect) {
  sandbox.location.hash = route;
  listeners.hashchange();
  assert(page().includes(expect), `click -> ${route} shows "${expect}"`);
}

(async () => {
  await new Promise(r => setTimeout(r, 30)); // auth init
  assert(els.grid.innerHTML.includes('Sold by'), 'home grid renders with seller names');
  assert(els.grid.innerHTML.includes("go('#/product/"), 'product cards are clickable to product page');
  assert(els.cats.innerHTML.includes("go('#/category/"), 'category icons navigate');

  const first = sandbox.PRODUCTS[0];
  click('#/product/' + first.id, 'Related products');
  assert(page().includes('Sold by'), 'product page shows merchant/store');
  click('#/category/electronics', 'Electronics');
  click('#/categories', 'All categories');
  click('#/deals', 'Deals');
  click('#/best', 'Best Sellers');
  click('#/search/headphones', 'headphones');
  click('#/store/' + encodeURIComponent(sandbox.sellerStore(first)), sandbox.sellerStore(first));
  click('#/admin', 'Admin Central');
  click('#/prime', 'Prime');
  click('#/delivery', 'Delivery to Cairo');
  click('#/orders', 'Your Orders');

  // cart + checkout clicks
  sandbox.add(first.id);
  click('#/cart', 'Shopping Cart');
  assert(page().includes(first.name), 'cart page lists added product');
  click('#/checkout', 'Secure checkout');
  assert(page().includes('VISA') && page().includes('DEMO — no real charge'), 'checkout offers Visa demo payment');
  sandbox.document.getElementById('visaNumber').value = '4242 4242 4242 4242';
  sandbox.document.getElementById('visaName').value = 'AHMED FARAG';
  sandbox.document.getElementById('visaExpiry').value = '12/28';
  sandbox.document.getElementById('visaCvv').value = '123';
  await sandbox.placeOrderPay(123.45);
  assert(page().includes('Visa •••• 4242'), 'Visa demo payment -> order shows Visa last4');
  sandbox.add(first.id); click('#/checkout', 'Secure checkout');
  sandbox.document.getElementById('visaNumber').value = '4242 4242 4242 4241';
  sandbox.document.getElementById('visaName').value = 'AHMED FARAG';
  sandbox.document.getElementById('visaExpiry').value = '12/28';
  sandbox.document.getElementById('visaCvv').value = '123';
  await sandbox.placeOrderPay(123.45);
  assert(sandbox.document.getElementById('visaError').textContent.includes('valid card'), 'invalid Visa blocked with error');
  sandbox.placeOrder(123.45);
  assert(page().includes('Order placed'), 'place order -> confirmation page');
  click('#/orders', 'SS-');

  // merchant flow clicks: register -> publish -> product page with store name
  sandbox.openAuth('merchant');
  assert(page().includes('Register as a merchant'), 'merchant registration page');
  sandbox.document.getElementById('aName').value = 'Mona'; sandbox.document.getElementById('aEmail').value = 'mona@test.com';
  sandbox.document.getElementById('aPass').value = 'secret1'; sandbox.document.getElementById('aStore').value = 'Mona Store'; sandbox.document.getElementById('aCity').value = 'Cairo';
  await sandbox.submitAuth('merchant');
  await new Promise(r => setTimeout(r, 30));
  assert(page().includes('Seller Central'), 'after merchant signup -> Seller Central page');
  sandbox.document.getElementById('pName').value = 'Magic Lamp'; sandbox.document.getElementById('pCat').value = 'home'; sandbox.document.getElementById('pEmoji').value = '🪔';
  sandbox.document.getElementById('pPrice').value = '25'; sandbox.document.getElementById('pList').value = '40'; sandbox.document.getElementById('pStock').value = '5'; sandbox.document.getElementById('pDesc').value = 'Bright';
  await sandbox.publish();
  await new Promise(r => setTimeout(r, 30));
  assert(page().includes('Magic Lamp'), 'published product listed in Seller Central');
  const mine = sandbox.PRODUCTS.find(p => p.name === 'Magic Lamp');
  assert(mine && mine.merchantName === 'Mona' && mine.storeName === 'Mona Store', 'product carries merchant + store name');
  click('#/product/' + mine.id, 'Mona Store');
  click('#/store/Mona%20Store', 'Magic Lamp');
  await sandbox.signOut();
  assert(!sandbox.me, 'sign out works');
  click('#/account', 'Sign in');
  console.log('ALL CLICK TESTS PASSED');
})().catch(e => { console.error(e); process.exit(1); });
