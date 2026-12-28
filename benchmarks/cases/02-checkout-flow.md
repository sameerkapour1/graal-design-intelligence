# Case 02 — Checkout Flow (frozen brief v1, 2026-12-28)
Product: "Kaya Store", small online shop selling a solar lantern. User: first-time buyer on a low-end Android phone, cautious with money.
Deliverable: runnable static HTML/CSS/JS, mobile-first, also works 1280x800. Free fonts/assets only. WCAG 2.2 AA targets.
Required: product summary (Solar Lantern Pro, $24.00, qty selector); price breakdown always visible: subtotal, delivery $3.50, total updates with qty — big number = exact amount paid today, no hidden fees, no fake discounts; form: name, phone, delivery address, payment choice (cash on delivery / mobile money) with honest explanation of when money is taken; inline validation with helpful errors (test: empty phone, invalid phone); order review step before confirm; confirmation state with order number and what happens next; trust elements that are true within the fiction (delivery estimate 2-3 days, returns note).
Forbidden: pre-ticked add-ons, countdown timers, fake scarcity, card fields (no real payment), colour-only errors.
Success looks like: cautious buyer understands total, timing of payment, and next step without help; errors are recoverable.
