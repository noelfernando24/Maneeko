# MANEEKO: Bank-approved dynamic UPI QR acceptance specification

Decision recorded 2026-11-30: Only **acquiring-bank-approved merchant dynamic QR** will be used for checkout. Do not use YouPI-PG for live collections. Do not infer bank approval merely because a QR encodes a merchant VPA.

## Customer journey (one QR per complete cart)
1. Customer adjusts pack quantities. UI recalculates one cart total; no QR is generated per item.
2. Customer confirms delivery serviceability, address, delivery fee, applicable tax and offers.
3. Server independently re-prices SKU and quantity, validates stock, computes final amount in paise and creates an immutable order/quote with unique order ID and idempotency key.
4. On **Pay now**, backend calls the contracted acquirer/bank dynamic-QR create API using the unique order reference, exact payable amount, authorised merchant ID/VPA and signed server credentials.
5. Website displays exactly one bank-issued QR for the whole order, plus exact total and registered merchant name. Show UPI intent on same-device mobile if bank supports it. Follow bank/NPCI QR branding and display requirements.
6. State is PENDING_PAYMENT. Customer scans through UPI application and authorises payment.
7. Bank/acquirer transaction-status response and/or authenticated webhook is checked, with server-side lookup, signature validation, order/reference, merchant, amount, currency, replay and duplicate protection.
8. Only verified SUCCESS changes order to PAID and triggers receipt and fulfilment; unknown/timeout/failed remain pending or failed. Reconcile and handle late payments/refunds. Never approve on screenshots, customer UTR claims, redirects or SMS alone.
9. Cart updates after QR creation must cancel/invalidate old checkout attempt and create a new quote/QR (subject to bank expiry/cancellation support). The first QR must never be silently reused for a changed amount.

## Bank onboarding questions
- Confirm merchant business name, approved UPI VPA/MID, merchant category code and production/sandbox enablement.
- Obtain bank/acquirer dynamic QR API documentation (endpoint, auth, request/response, merchant transaction ID, expiry and QR payload/asset).
- Confirm QR reflects locked/fixed amount and one-time order reference, and bank/PSP treatment of manually changed amounts.
- Obtain verified payment status API and/or signed webhook contract, reconciliation files and refund API.
- Confirm settlement destination, MDR/fee schedule including RuPay credit on UPI / applicable categories, limits, support, failure and dispute handling.
- Confirm QR display/design approval requirements and supported UPI intent deep links.

## Technical design for MANEEKO
- Continue using static public GitHub Pages for storefront until a backend deployment is ready.
- Backend: private server function with secret-managed merchant bank credentials and Postgres order/payment attempts tables. Never put credentials, signing secrets or any settlement admin key in GitHub public code.
- `POST /api/checkout` accepts SKU quantities and address/pincode only; server returns an order ID and frozen amount, not client-specified price.
- `POST /api/orders/:id/upi-qr` creates idempotent payment attempt with bank and returns sanctioned QR/intent/expiry. Bank adapter implements create, status, verify webhook and refund.
- `GET /api/orders/:id` authenticated or opaque-capability scoped read returns restricted order and payment state.
- `POST /api/bank/upi-webhook` verifies signed webhook and updates state idempotently; backed up by independent status polling/reconciliation.
- Cart preview is not a bank-approved payment until integration credentials and production contract exist. Leave current demo disabled for money transfers.

## Shortlist: research use only
- `techpool/upi-qr-code-generator` can draw amount-specific UPI QR / intent, not bank-approved or verifying on its own.
- `bhar4t/upiqr` similar.
- `Centre-for-Information-Technology-India/upi-pg` demonstration.
- `youpi-pg/YouPI-PG` declares experimental, not production-ready.
- `github.com/NPCI` is the official open-source organisation; not a public merchant checkout API.
- Preferred production selection is **the API/service designated by MANEEKO's acquiring bank**, not a GitHub-hosted substitute.

## Acceptance criteria
- Given veg ×1 (₹175), paneer ×1 (₹210), final payable before other charges is ₹385 and **exactly one QR** exists for that order.
- Increasing veg to ×2 changes *uncommitted* cart to ₹560, not a second simultaneous QR.
- Bank-issued QR references immutable order and ₹560 only when that is confirmed final amount.
- Amount mismatch, expiry, duplicate callbacks and failed bank confirmation cannot mark order paid.
- Site never claims a transfer succeeded until bank-verified.
- Automated security and integration testing with bank sandbox before commercial rollout.
