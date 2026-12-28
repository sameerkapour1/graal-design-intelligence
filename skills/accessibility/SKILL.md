---
name: accessibility
description: Design and audit inclusive interfaces using semantic HTML, keyboard and assistive-technology behavior, WCAG guidance, reduced motion, contrast, zoom/reflow, and automated tools with explicit limitations.
license: MIT
metadata:
  author: GRAAL
  version: 0.2.0-dev
---

# Accessibility Engineering

## Standard

Use WCAG 2.2 AA as a practical baseline for web projects unless the product, jurisdiction, procurement standard, or user requirement calls for something else. Consult the current official WCAG and WAI-ARIA Authoring Practices Guide; do not treat this skill as a substitute for specialist assessment or legal advice.

**Law (Wave 2 P0):** WCAG 2.2 (Recommendation, 5 Oct 2023) AA is GRAAL's gate [#7]. WCAG 3.0 is a Working Draft, years from final, contrast algorithm TBD — watchlist only, **never gate on a draft** [#8]. APCA is advisory beside the ratio floor, never a replacement for it (§Contrast).

## Design and implementation checks

### Semantics and structure
- Use native HTML elements before ARIA.
- Use landmarks, logical heading hierarchy, lists, tables, labels, and correct form controls.
- Provide accessible names and descriptions; do not rely on placeholder text as a label.
- Ensure custom widgets follow the relevant ARIA pattern and keyboard contract.
- Declare `lang` and `dir`; mark in-page language changes; UTF-8 throughout [#11][#12]. Logical CSS properties only, so RTL mirroring cannot break reading/focus order geometry (see design-system skill §6).

### Keyboard and focus
- All functionality is keyboard operable.
- Focus order follows reading and task order.
- Focus is visible, not obscured (§2.4.11), and restored after dialogs/menus where appropriate.
- No keyboard traps except expected modal containment with escape/recovery.
- Support skip links and logical focus management in SPAs.

### Visual access
- Check text and non-text contrast against the required thresholds for the applicable WCAG criterion.
- Do not communicate meaning through color alone.
- Support text resizing and reflow; avoid fixed heights that clip content.
- Ensure hover-only content is also available via focus/touch.
- Check focus indicators and target size requirements (§2.5.8).

### Motion and sensory
- Respect `prefers-reduced-motion` and provide alternatives to essential motion.
- Avoid flashing content and disorienting transitions.
- Do not autoplay meaningful audio or video without appropriate controls.

### Forms and errors
- Associate labels and errors programmatically.
- Explain required formats before submission.
- Preserve user input after recoverable errors.
- Move focus or announce errors appropriately without excessive interruption.
- Confirm irreversible/destructive actions clearly.
- Never ask twice for information already given in the same process (§3.3.7); never put a cognitive-function test in front of authentication without an alternative (§3.3.8).

### Media and content
- Supply context-appropriate alt text; use empty alt for decorative images.
- Provide captions/transcripts for meaningful audio/video.
- Use plain language, descriptive links, and consistent terminology.
- Help mechanisms sit in the same relative place on every page (§3.2.6).

## WCAG 2.2 additions — explicit gates (Wave 2 P0)

These are the 2.2 additions agents most often miss; GRAAL checks each one explicitly, by name, on every audit [#7]. "We did WCAG" without this table filled in is not an audit.

| Criterion | Level | Gate | How to test | Typical fail |
|---|---|---|---|---|
| 2.4.11 Focus not obscured (minimum) | AA | Sticky headers/footers, cookie bars, chat widgets must not cover the focused element | Keyboard-tab through the whole page under every sticky layer; repeat at 320px width and 400% zoom; screenshot the worst case | Focused link hidden behind sticky header; focus ring half-covered by sticky footer CTA |
| 2.5.7 Dragging movements | AA | Every drag interaction has a single-pointer, non-drag alternative | For each drag (slider, reorder, map pan, swipe-to-delete): find the button/input equivalent and operate it with clicks only | Drag-only reorder list; slider with no numeric input or step buttons |
| 2.5.8 Target size (minimum) | AA | ≥24×24 CSS px, or the spacing exception (undersized targets spaced so 24px circles don't intersect) | Measure every target incl. icon buttons, pagination, table row actions, inline links in dense toolbars | 16px icon buttons packed edge-to-edge; 20px pagination numbers |
| 3.3.8 Accessible authentication (minimum) | AA | No cognitive-function test (memorise/transcribe) without alternative; allow paste, password managers, passkeys | Try to paste into password/OTP fields; check for transcription CAPTCHA with no alternative; confirm passkey/manager autofill works | Paste blocked on password field; "type the characters" CAPTCHA as only path |
| 3.2.6 Consistent help | A | Help in the same relative place on every page where it appears | Compare help/contact/chat placement across templates | Help link moves between header, footer, and absent |
| 3.3.7 Redundant entry | A | Never ask twice for information already given in the same process | Walk the full process (checkout, onboarding, application) listing every field asked twice | Billing address retyped when = shipping; email re-asked after account creation |

### 2.4.11 Focus not obscured — test protocol

1. Inventory every sticky/fixed layer: header, footer CTA bar, cookie banner, chat bubble, sticky table header, bottom nav.
2. Tab from top to bottom with keyboard only, at desktop width, 320px width, and 400% zoom. The focused element and its indicator must be fully visible at each stop — scroll-margin/`scroll-padding` on the scroll container is the usual fix (`scroll-padding-top` ≥ sticky header height).
3. Repeat with banners/widgets in their expanded state (cookie bar shown, chat open).
4. Record pass/fail per sticky layer; a single obscured stop fails the gate.

### 2.5.8 Target size — floor vs craft target

24×24 CSS px is the legal AA floor, **not the design target**. GRAAL's craft default stays ≥44×44px on touch surfaces (48px primary mobile); dense 32px controls only on pointer-first admin with spacing compensation. Exceptions in the criterion (spacing, inline-in-text, user-agent-determined, essential presentation) must be named per target when claimed — "it's small but spaced" without the 24px-circle check is not a claim, it's a hope. Sub-24px targets are also an anti-pattern-linter rule [#28].

### 3.3.7 Redundant entry — audit checklist (checkout-critical)

- [ ] Billing = shipping reuse offered (checkbox/toggle), prefilled, editable — never retyped from blank.
- [ ] Known account data (name, email, address, phone) prefilled from account, not re-asked.
- [ ] Multi-step forms carry entries forward; going back and forth loses nothing.
- [ ] Same-process re-asks are auto-populated or selectable, except where re-entry is essential (e.g. security confirmation) — and that exception is stated.
- [ ] Error recovery never clears already-entered fields (retain all input, Wave 1 law).

### 3.3.8 Accessible authentication — checklist

- [ ] Paste allowed in password and one-time-code fields (no `onpaste` blocking).
- [ ] Password managers and passkeys work: correct `autocomplete` (`current-password`, `new-password`, `one-time-code`), no field tricks that break autofill.
- [ ] No memorise/transcribe test as the only path: CAPTCHA, if any, has a non-cognitive alternative.
- [ ] Login does not require recalling information from another screen without it being visible/copyable.

## Contrast — ratio is law, APCA is advisory (Wave 2 P0)

WCAG 2 ratios (4.5:1 body text, 3:1 large text/UI) remain the pass/fail floor [#9]. APCA perceptual Lc runs beside it as a readability layer — polarity-, size- and weight-aware where ratios are blind [#9].

| APCA Lc | Use | GRAAL status |
|---|---|---|
| 90 | Preferred body text | Target for primary reading text |
| 75 | Minimum body text | **Warning below this, even if 4.5:1 passes** |
| 60 | Content text (larger/non-body) | Minimum for content |
| 45 | Headlines / large text | Minimum for headlines |
| 30 | Spot text (placeholders, disabled-adjacent, large bold) | Floor for spot use only |
| 15 | Invisibility floor | Below this = effectively invisible; never ship meaningful content here |

A design can pass 4.5:1 and still read poorly (thin light text on mid-tone); Lc <75 body text is a GRAAL warning even when the ratio passes. Report both numbers per text/background pair: ratio (law, pass/fail) and Lc (advisory, warn/pass). Check dark-mode polarity separately; never blind-invert. APCA's algorithm licence must be checked before embedding its code; citing Lc targets is fine [#9].

## Test strategy — automation + judgement split (Wave 2 P0)

1. Automated scan using axe-core or an equivalent tool (gate below).
2. Keyboard-only walkthrough, including the 2.4.11 sticky-layer protocol.
3. Zoom and reflow review (200% text, 400% zoom / 320px reflow, WCAG 1.4.10).
4. Contrast measurement — ratio + APCA Lc pairs.
5. Screen-reader spot checks with supported platforms.
6. Touch and mobile review — target sizes measured, dragging alternatives operated.
7. Manual review of custom widgets and dynamic announcements.
8. Process walk for redundant entry (3.3.7) and authentication (3.3.8) where forms/login exist.
9. RTL + pseudo-locale (+40% expansion) screenshot pass where i18n ships.

### axe gate

axe-core (MPL-2.0) runs in CI via Playwright/Puppeteer wrappers: **0 critical, 0 serious** is a hard gate [#10].

| Setting | GRAAL value |
|---|---|
| Tags | `wcag2a`, `wcag2aa`, `wcag21aa`, `wcag22aa` |
| Hard fail | Any critical or serious violation |
| Logged fix-or-waive | Moderate/minor, each with owner or written waiver |
| Coverage | Every template/route state that ships: default, empty, error, modal-open, menu-open — not just the happy-path page |
| Waivers | Named rule + element + reason + expiry; silent rule-disabling is a defect |

### Manual-judgement list (axe cannot decide these)

axe only decides DOM-decidable rules; an axe-clean page is necessary, never sufficient [#10]. Each item below needs a human/agent judgement recorded in the audit, signed off explicitly:

- [ ] Focus order sanity (tab order = reading/task order, no positive `tabindex`)
- [ ] Focus-not-obscured under sticky UI (2.4.11 protocol above)
- [ ] Meaningful sequence (reading order survives CSS removal/reordering)
- [ ] Error identification quality (what + how to fix, not just red borders)
- [ ] Target spacing in dense toolbars (2.5.8 spacing-exception geometry)
- [ ] Dragging alternatives present and operable (2.5.7)
- [ ] Redundant-entry audit (3.3.7) and accessible-authentication check (3.3.8)
- [ ] Accessible names are meaningful, not merely present ("button", "click here" fail judgement, pass axe)
- [ ] Live-region announcements are timely and not excessive

Automated tools detect only a subset of issues. Never claim full WCAG conformance from axe/Lighthouse alone. Record browser, assistive technology, test cases, results, and untested criteria.

## Numeric gates (P0 — hard thresholds)

| Gate | Threshold |
|---|---|
| axe-core (wcag2a/aa, 21aa, 22aa tags) | **0 critical, 0 serious**; moderate/minor logged fix-or-waive |
| Lighthouse Accessibility | **≥95** |
| Contrast | WCAG AA **4.5:1** text, **3:1** large text/UI; APCA Lc **90** preferred body, **75** min body (warn below even if ratio passes), 60 content, 45 headlines, 30 spot, 15 invisibility floor |
| Tap targets | **≥44×44px** touch surfaces (48 primary mobile); **24×24 CSS px** is the WCAG 2.2 AA floor (2.5.8, or spacing exception), not the target; dense 32px controls only pointer-first admin with spacing compensation |
| Focus indicator | 2px outline + 2px offset, high-contrast token, instant (no fade delay); trust-grade focus colour class `#ffdd00`; never `outline:none` unreplaced; never obscured by sticky layers (2.4.11) |
| Overflow/reflow | No horizontal overflow at 390px; support 200% text scaling and 400% zoom reflow (1.4.10); fluid type max ≤2.5× min; body floor 11px micro-label, 16–17px reading body |
| Motion | `prefers-reduced-motion` fallback on every animation (instant/opacity); autoplaying motion >5s pausable (WCAG 2.2.2) |
| Authentication | Paste + password managers + passkeys allowed; no cognitive-function test without alternative (3.3.8) |
| Redundant entry | Zero same-process re-asks without auto-populate/select or stated essential exception (3.3.7) |
| Console | 0 errors during a11y test runs |

## Behaviour contracts (P0)

Authority: React Aria depth bar → Radix/Base UI contracts → APG patterns. Hand-rolled widget that cannot meet its contract = use the primitive.

- Universal: keyboard-only operable; tab order = visual order; no positive `tabindex`; skip-link on shells; colour never sole meaning carrier; every control has accessible name; icon-only = `aria-label` + tooltip; decorative icons `aria-hidden`.
- Select/combobox: ↑/↓, Enter, Esc, type-ahead, Home/End; one focus pattern (trigger + activedescendant OR roving), never hybrid; `aria-expanded/selected`.
- Tabs: ←/→, Home/End, roving tabindex (one tab stop), `aria-selected/controls`, activation mode declared.
- Menu: ↑/↓, Enter, Esc, type-ahead; focus in on open, return to trigger on close.
- Modal: focus trap, Esc closes (unless destructive-in-progress), initial focus safest element, return focus to invoker, `role=dialog aria-modal`, background inert.
- Toast: never steals focus; `role=status` polite, `role=alert` only urgent; live region in DOM before injection; error persists ≥8s; critical errors never toast-only.
- Table: `<th scope>`, `aria-sort`, caption/label naming dataset; arrow-key grid only for true data grids.
- Forms: label 12 above persistent, `aria-describedby` → helper+error, `aria-invalid`, correct autocomplete/inputmode; reward-early-punish-late (blur validate, live recheck after first error); error summary with anchor links + focus moved on submit; retain all input.
- State change focus: route change → main heading; item deleted → next item/heading + Undo toast, never drop to `<body>`; async load → polite announcement, no focus theft.
- Disabled: readable ≥3:1 target, reason nearby; if user must discover why, `aria-disabled` + explanation beats removing from tab order.
- Draggable anything: single-pointer non-drag alternative shipped in the same release (2.5.7), not "planned".

## Ship-gate checklist (Wave 2 accessibility)

- [ ] WCAG 2.2 AA checklist incl. 2.4.11 / 2.5.7 / 2.5.8 / 3.3.8 / 3.3.7 / 3.2.6 filled in per criterion [#7]
- [ ] axe 0 critical/serious in CI across shipped states; moderate/minor fix-or-waive logged [#10]
- [ ] Manual-judgement list signed — axe-clean alone never claimed as conformance [#10]
- [ ] Contrast: ratio floor passes everywhere; APCA Lc ≥75 body advisory checked, warnings recorded [#9]
- [ ] Keyboard walk under every sticky layer; 320px + 400% zoom reflow pass
- [ ] Checkout/auth processes walked for redundant entry and cognitive-test barriers

> **P0 payload source:** Data Collect Wave 1 distillation — `research/data-collect/wave1/distilled/` (visual-qa-loop.md, craft-recipe.md, component-state-matrix.md), from 118 atlas sources in `research/data-collect/wave1/`. Values marked ⚠️ are unverified GRAAL defaults, never cite as research.
>
> **Wave 2 payload source:** Data Collect Wave 2 distillation — `research/data-collect/wave2/distilled/` (core-systems-recipe.md), from the 32-source atlas `research/data-collect/wave2/04-core-systems.md`, verified live 2026-12-28. Bracketed numbers [#n] are atlas entry numbers in that file. Paid tools are landscape knowledge, never GRAAL backbone.
