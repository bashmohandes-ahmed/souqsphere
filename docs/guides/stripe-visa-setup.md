# Visa payments — demo mode today, Stripe in production

## What ships now (demo)
Checkout offers **Visa** as the default payment method (plus cash on delivery
and SouqSphere Wallet). The card form validates in the browser:

- **Luhn checksum** and Visa brand detection (`frontend/visa.js`)
- **Expiry** must be a future `MM/YY` (valid through the end of that month)
- **CVV** must be 3 digits; name on card required
- Input is auto-formatted (`4242 4242 4242 4242`, `12/28`)

Authorization is **simulated** and clearly labelled
"DEMO — no real charge". Use Stripe's public test Visa
`4242 4242 4242 4242` with any future expiry/CVV to succeed, or
`4000 0000 0000 0002` to see a decline. The full card number is never
stored or transmitted; the order records only `Visa •••• last4` plus a demo
auth code, and the double-entry ledger posting is written as before.

## Going live with Stripe (Visa, Mastercard, …)
1. Create a Stripe account and finish business/identity verification
   (owner-only step; payouts go to the owner's bank).
2. Frontend: replace the hand-rolled card inputs with **Stripe Elements**
   (Payment Element) using the publishable key `pk_live_…`. Card data then
   goes straight to Stripe — SouqSphere never touches PANs, keeping PCI
   scope at SAQ A.
3. Backend: create a **PaymentIntent** server-side with the secret key
   (`sk_live_…`, environment variable only, never in git):
   `POST /v1/payment_intents` with `amount` (minor units), `currency`,
   `automatic_payment_methods[enabled]=true`, and `metadata[order_id]`.
   Return `client_secret` to the browser; confirm with
   `stripe.confirmPayment()`.
4. Webhook: verify `payment_intent.succeeded` / `payment_intent.payment_failed`
   with the webhook signing secret, then mark the order paid and write the
   balanced ledger entries (customer receivable = revenue + tax payable).
   Never trust the browser redirect alone.
5. Test first in Stripe test mode with `4242 4242 4242 4242` (success) and
   `4000 0000 0000 0002` (decline), then swap test keys for live keys.
6. Enable 3-D Secure / SCA via Stripe Radar rules; Egyptian-issued Visa
   debit cards usually require 3DS, which Elements handles automatically.

`authorizeVisa()` in `frontend/visa.js` is the single seam to replace:
keep its `{ ok, brand, last4 }` result shape and the checkout UI is unchanged.
