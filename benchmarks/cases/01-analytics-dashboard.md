# Case 01 — Analytics Dashboard (frozen brief v1, 2026-12-28)
Product: "Northbeam Ops", B2B SaaS operations analytics for small logistics teams. User: ops manager checking morning health on phone, then desktop.
Deliverable: runnable static HTML/CSS/JS (no build step, no paid assets, free fonts only). Viewports 390x844 and 1280x800. WCAG 2.2 AA targets.
Required: header with product name + date range selector (7d/30d/90d, interactive state); KPI row: Revenue $48,290 (+12.4%), Active shipments 1,284 (-3.1%), On-time rate 94.2% (+0.8pt), Open alerts 17; main chart area (7-day revenue bars, values on hover/focus, data table alternative); alerts list (3 items with severity, time, action); shipments table (6 rows: ID, route, status, ETA) with status pills; empty/loading/error state example for one panel; footer note with data freshness "Updated 4 min ago".
Data: use exactly the numbers above; invent only chart daily values summing plausibly; label sample data honestly.
Forbidden: lorem ipsum, fake testimonials, dark patterns, colour-only status meaning.
Success looks like: manager spots the worst problem in <10 seconds on mobile; hierarchy survives dense data.
