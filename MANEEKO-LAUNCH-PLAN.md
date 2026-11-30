# MANEEKO launch plan

## What is actually verified (30 November 2026)
- [x] Existing GitHub repository includes a static brand website and product/enquiry presentation.
- [x] Existing website connects its enquiry form to Formspree ID `xzereqao` in code. **Delivery of an actual submission has not been independently verified.**
- [x] Website includes brand image and Manee mascot assets.
- [x] Initial costing and staffing assumptions were discussed.
- [x] A *new checkout prototype* and *local-browser launch tracker* were added on this feature branch.
- [ ] No confirmed factory installation, completed licence, physical procurement or live e-commerce backend has been verified.

## Go/no-go construction sequence
1. Measure and approve floor plan plus one-way workflow.
2. Confirm civil partitions, food-safe cleanable surfaces, plumbing/drainage, handwash stations, ventilation and electrical load schedule.
3. Complete electrical/plumbing rough-ins before artificial wall and finishes; commission dedicated freezer circuits and alarms.
4. Install stainless-steel worktables, storage racks, meat handling zones, freezers, grinders, mixers, batch scales and packaging stations.
5. Document food safety programme, cleaning SOPs, potable-water test, temperature controls, shelf-life testing, batch traceability, staff training and licenses.
6. Run pilot batches, cleaning validation, freezing/transport tests and records review before commercial production.

## Website sequence
1. Lock product variants, 24-piece retail prices, inventory, product imagery, Bengaluru delivery pincodes and outside-market interest-capture rules.
2. Replace demo catalog with managed SKUs and a trusted server-side cart/order quote.
3. Create real order ID; price on server; prevent tampering and duplicate submissions.
4. Obtain a business merchant UPI acceptance arrangement from bank/approved acquirer; configure merchant VPA and amount-specific QR or PSP-issued dynamic QR, subject to approvals.
5. Use secure backend and verified bank/acquirer confirmation or reconciled records to transition payment pending → paid. A UTR claim, scan, redirect, SMS/email observer alone must **never** mark paid.
6. Create orders dashboard with customer consent, delivery address, stock reservation, payment pending/verified/failed, fulfilment and refund controls.
7. Harden rate limits, secret handling, backups, privacy, logging, tax invoice logic, mobile checkout and receipt notifications.
8. Deploy backend and test controlled real-money flow only after bank/compliance/security clearance.

## Payment architecture and caveat
Public GitHub Pages serves static files. It **cannot securely hold payment merchant secrets, validate payments against bank records or persist central orders**. For a real store use a backend (for example Node.js + hosted Postgres/Supabase with restricted RLS), server-side order/pricing API and bank-supported merchant UPI integration.

YouPI-PG is explicitly labelled **experimental, not audited/approved or production-ready** by its maintainers. Do not simply install it and treat its QR or webhook as proof of settlement; its manual-review integration guide requires authenticated admin verification. Prefer a bank-provided or approved merchant UPI QR integration if the objective is minimizing card/gateway fees with reliable reconciliation. Check current transaction-category MDR/fees with bank: not all UPI/payment methods are free.

## Existing commercial inputs (not confirmed production recipes)
- 21 g momo; 24 pieces/consumer pack.
- Planning selling prices: veg ₹175, paneer ₹210, chicken ₹210, Kurkure ₹225 per 24-pack.
- Personnel discussed: three chefs ₹25,000 each, supervisor ₹20,000, cleaner ₹10,000, security ₹10,000.
- Proposed freezers: two Rockwell 550 L units.
- Bengaluru-only first delivery market, with interest capture elsewhere.

## Operational ownership
Assign a responsible person, budget, due date and completion evidence before marking the physical checklist tasks as done. Launch tracker lives at `launch-tracker.html`; its status is local browser only and JSON-exportable.
