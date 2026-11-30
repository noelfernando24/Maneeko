# Federal Bank merchant UPI integration — blocked pending bank contract

Federal Bank confirms QR payments, dynamic VPA and UPI acquiring capabilities in its Q4 FY26 presentation: https://www.federal.bank.in/documents/10180/1148302941/Q4FY26%2BQuarterly%2BPresentation_Exchange%2BIntimation.pdf/a3ff4eb7-e667-12d7-ff26-12b4f11351e9?t=1777455828364
Merchant onboarding: https://www.federal.bank.in/payment-gateway
NPCI merchant FAQ: https://www.npci.org.in/what-we-do/upi/faqs

## Status
Bank selected: Federal Bank. Direct merchant acquiring preferred; commercial eligibility, exact dynamic QR endpoint, credentials, authentication, callback schema, status and fees not yet confirmed. Do not invent bank endpoint or use personal VPA. No locally generated payable QR allowed. Storefront shows only non-payable checkout preview.

## Onboarding request
Request direct e-commerce merchant UPI acquiring for N L Industries / MANEEKO, merchant ID/VPA, MCC, fixed-amount single-use dynamic QR, expiry and cancellation, mobile intent, sandbox and production credentials, authentication/security and IP requirements, authenticated status/webhook, refund, reconciliation, settlement SLA and written fees. Confirm if direct onboarding is offered to small merchants. Submit application/agreement and applicable entity KYC, PAN, account proof, GST/FSSAI/business documents, website policies as requested by bank. Do not commit sensitive data.

## Internal interface (not Federal Bank API names)
POST /api/checkout: server validates SKUs, stock, delivery charges and tax, persists immutable order and payable paise.
POST /api/orders/:id/upi-qr: server calls approved bank create flow with idempotency and unique reference; return one sanctioned QR and expiry, optional mobile intent. No client-supplied amount.
GET /api/orders/:id: restricted authenticated or opaque-token status lookup.
POST /api/payments/federal-bank/callback: verify raw request using actual bank contract, reject replay, match order reference, amount, currency and merchant, atomically update verified state. Independently query trusted bank status if necessary. Never infer success from redirect, screenshot, SMS or UTR alone.
Reconciliation: compare bank records, flag duplicate/late/mismatched credits, refund through approved process.

## Release gates
Obtain written commercial quote (ordinary bank-account UPI MDR generally zero, separate authorised service/setup fees to confirm); implement actual contract, secure India-hosted backend/database where required, secret manager, rate limiting and backups; pass bank UAT for fixed amount, same amount concurrent orders, duplicate and delayed callbacks, failed/expired QR, cart edit and refund. Obtain bank production approval. No live deployment until all gates satisfied.
