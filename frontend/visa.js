/* SouqSphere Visa payment — DEMO MODE.
   Validates card input client-side (Luhn, expiry, CVV, brand) and simulates
   authorization. No real charge ever happens here and the full card number
   is never stored or sent anywhere: only brand + last 4 digits are kept on
   the order. For production, swap authorizeVisa() for Stripe.js Elements +
   a server PaymentIntent — see docs/guides/stripe-visa-setup.md. */
(function (root) {
  'use strict';
  function digits(s) { return String(s || '').replace(/\D/g, ''); }
  function luhn(num) {
    const d = digits(num);
    if (d.length < 13 || d.length > 19) return false;
    let sum = 0, alt = false;
    for (let i = d.length - 1; i >= 0; i--) {
      let n = +d[i];
      if (alt) { n *= 2; if (n > 9) n -= 9; }
      sum += n; alt = !alt;
    }
    return sum % 10 === 0;
  }
  function brand(num) {
    const d = digits(num);
    if (/^4/.test(d)) return 'Visa';
    if (/^(5[1-5]|2[2-7])/.test(d)) return 'Mastercard';
    if (/^3[47]/.test(d)) return 'Amex';
    if (/^6(011|5)/.test(d)) return 'Discover';
    return d ? 'Card' : '';
  }
  function formatNumber(num) {
    return digits(num).slice(0, 19).replace(/(\d{4})(?=\d)/g, '$1 ');
  }
  function formatExpiry(v) {
    const d = digits(v).slice(0, 4);
    return d.length > 2 ? d.slice(0, 2) + '/' + d.slice(2) : d;
  }
  function validExpiry(v, now) {
    const m = String(v || '').match(/^(\d{2})\/(\d{2})$/);
    if (!m) return false;
    const month = +m[1], year = 2000 + +m[2];
    if (month < 1 || month > 12) return false;
    const t = now || new Date();
    // Card is valid through the end of its expiry month.
    return year > t.getFullYear() || (year === t.getFullYear() && month >= t.getMonth() + 1);
  }
  function validateCard(card, now) {
    const errors = {};
    const num = digits(card && card.number);
    if (!luhn(num)) errors.number = 'Enter a valid card number.';
    else if (brand(num) !== 'Visa') errors.number = 'Only Visa cards are accepted here.';
    if (!String(card && card.name || '').trim()) errors.name = 'Enter the name on the card.';
    if (!validExpiry(card && card.expiry, now)) errors.expiry = 'Enter a future expiry date (MM/YY).';
    if (!/^\d{3}$/.test(digits(card && card.cvv))) errors.cvv = 'Enter the 3-digit CVV.';
    return { ok: Object.keys(errors).length === 0, errors,
             brand: brand(num), last4: num.slice(-4) };
  }
  /* Demo authorization: resolves like a gateway would, charges nothing.
     Stripe's public test Visa 4242 4242 4242 4242 always succeeds;
     4000 0000 0000 0002 simulates a decline, like Stripe test mode. */
  function authorizeVisa(card, amount) {
    const v = validateCard(card);
    if (!v.ok) return Promise.resolve({ ok: false, errors: v.errors });
    return new Promise(resolve => setTimeout(() => {
      if (digits(card.number) === '4000000000000002')
        resolve({ ok: false, declined: true, message: 'Card declined (demo). Try the test Visa 4242 4242 4242 4242.' });
      else
        resolve({ ok: true, demo: true, brand: v.brand, last4: v.last4,
                  amount, authCode: 'DEMO-' + Math.random().toString(36).slice(2, 8).toUpperCase() });
    }, 600));
  }
  const api = { digits, luhn, brand, formatNumber, formatExpiry, validExpiry, validateCard, authorizeVisa };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  root.SouqVisa = api;
})(typeof window !== 'undefined' ? window : globalThis);
