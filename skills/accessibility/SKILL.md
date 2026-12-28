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

## Design and implementation checks

### Semantics and structure
- Use native HTML elements before ARIA.
- Use landmarks, logical heading hierarchy, lists, tables, labels, and correct form controls.
- Provide accessible names and descriptions; do not rely on placeholder text as a label.
- Ensure custom widgets follow the relevant ARIA pattern and keyboard contract.

### Keyboard and focus
- All functionality is keyboard operable.
- Focus order follows reading and task order.
- Focus is visible, not obscured, and restored after dialogs/menus where appropriate.
- No keyboard traps except expected modal containment with escape/recovery.
- Support skip links and logical focus management in SPAs.

### Visual access
- Check text and non-text contrast against the required thresholds for the applicable WCAG criterion.
- Do not communicate meaning through color alone.
- Support text resizing and reflow; avoid fixed heights that clip content.
- Ensure hover-only content is also available via focus/touch.
- Check focus indicators and target size requirements.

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

### Media and content
- Supply context-appropriate alt text; use empty alt for decorative images.
- Provide captions/transcripts for meaningful audio/video.
- Use plain language, descriptive links, and consistent terminology.

## Test strategy

1. Automated scan using axe-core or an equivalent tool.
2. Keyboard-only walkthrough.
3. Zoom and reflow review.
4. Contrast measurement.
5. Screen-reader spot checks with supported platforms.
6. Touch and mobile review.
7. Manual review of custom widgets and dynamic announcements.

Automated tools detect only a subset of issues. Never claim full WCAG conformance from axe/Lighthouse alone. Record browser, assistive technology, test cases, results, and untested criteria.

## Numeric gates (P0 — hard thresholds)

| Gate | Threshold |
|---|---|
| axe-core (wcag2a/aa, 21aa, 22aa tags) | **0 critical, 0 serious**; moderate/minor logged fix-or-waive |
| Lighthouse Accessibility | **≥95** |
| Contrast | WCAG AA **4.5:1** text, **3:1** large text/UI; APCA spot-check Lc **75** min body, 90 preferred, 60 content, 45 headlines |
| Tap targets | **≥44×44px** touch surfaces (48 primary mobile); 24px is the WCAG 2.2 AA floor, not the target; dense 32px controls only pointer-first admin with spacing compensation |
| Focus indicator | 2px outline + 2px offset, high-contrast token, instant (no fade delay); trust-grade focus colour class `#ffdd00`; never `outline:none` unreplaced |
| Overflow/reflow | No horizontal overflow at 390px; support 200% text scaling; body floor 11px micro-label, 16–17px reading body |
| Motion | `prefers-reduced-motion` fallback on every animation (instant/opacity); autoplaying motion >5s pausable (WCAG 2.2.2) |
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


> **P0 payload source:** Data Collect Wave 1 distillation — `research/data-collect/wave1/distilled/` (visual-qa-loop.md, craft-recipe.md, component-state-matrix.md), from 118 atlas sources in `research/data-collect/wave1/`. Values marked ⚠️ are unverified GRAAL defaults, never cite as research.
