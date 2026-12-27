---
name: accessibility
description: Design and audit inclusive interfaces using semantic HTML, keyboard and assistive-technology behavior, WCAG guidance, reduced motion, contrast, zoom/reflow, and automated tools with explicit limitations.
license: MIT
metadata:
  author: GRAAL
  version: 0.1.0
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
