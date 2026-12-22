/* Visa validation + demo authorization tests. Run: node tests/test_visa.js */
const fs = require('fs'), path = require('path');
const V = require('../frontend/visa.js');
const assert = (c, m) => { if (!c) throw new Error('FAIL: ' + m); console.log('ok -', m); };
const now = new Date(2026, 11, 22);

assert(V.luhn('4242 4242 4242 4242'), 'Luhn accepts Stripe test Visa');
assert(!V.luhn('4242 4242 4242 4241'), 'Luhn rejects bad checksum');
assert(V.brand('4242424242424242') === 'Visa', 'brand detects Visa');
assert(V.brand('5555555555554444') === 'Mastercard', 'brand detects Mastercard');
assert(V.formatNumber('4242424242424242') === '4242 4242 4242 4242', 'number grouped in 4s');
assert(V.formatExpiry('1228') === '12/28', 'expiry formatted MM/YY');
assert(V.validExpiry('12/26', now), 'expiry current month valid');
assert(!V.validExpiry('11/26', now), 'expiry past month rejected');
assert(!V.validExpiry('13/28', now), 'expiry month 13 rejected');
assert(!V.validExpiry('1/28', now), 'expiry malformed rejected');

const good = { number: '4242 4242 4242 4242', name: 'AHMED FARAG', expiry: '12/28', cvv: '123' };
assert(V.validateCard(good, now).ok, 'valid Visa passes');
assert(V.validateCard(good, now).last4 === '4242', 'last4 extracted');
assert(!V.validateCard({ ...good, number: '5555 5555 5555 4444' }, now).ok, 'non-Visa rejected');
assert(!V.validateCard({ ...good, cvv: '12' }, now).ok, 'short CVV rejected');
assert(!V.validateCard({ ...good, name: ' ' }, now).ok, 'blank name rejected');
assert(!V.validateCard({ ...good, expiry: '01/20' }, now).ok, 'expired card rejected');

const html = fs.readFileSync(path.join(__dirname, '..', 'index.html'), 'utf8');
assert(html.includes('id="visaForm"') && html.includes('DEMO — no real charge'), 'checkout shows Visa form + demo notice');
assert(html.includes('frontend/visa.js'), 'visa.js loaded by storefront');
assert(!html.includes("localStorage.setItem('ss_card'"), 'full card number never persisted');

(async () => {
  const ok = await V.authorizeVisa(good, 129);
  assert(ok.ok && ok.demo && ok.last4 === '4242', 'demo authorization succeeds, charges nothing');
  const declined = await V.authorizeVisa({ ...good, number: '4000 0000 0000 0002' }, 129);
  assert(!declined.ok && declined.declined, 'demo decline card declines');
  console.log('ALL VISA TESTS PASSED');
})();
