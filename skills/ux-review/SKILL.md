---
name: ux-review
description: Perform a rigorous heuristic and task-based UX critique of an existing interface, identify user-impacting problems, prioritize fixes, and verify that proposed changes improve the experience.
license: MIT
metadata:
  author: GRAAL
  version: 0.1.0
---

# UX Review

## Objective

Critique the experience as a product designer, not as a styling linter.

## Review lenses

1. **Task fit:** Can the intended user accomplish the primary job?
2. **Hierarchy:** Is the next action and most important information obvious?
3. **System feedback:** Are loading, saving, progress, success, and errors visible and timely?
4. **Mental model:** Do labels, navigation, and behaviors match user expectations?
5. **Control and recovery:** Can users undo, cancel, go back, revise, and recover from mistakes?
6. **Consistency:** Are similar things presented and operated similarly?
7. **Error prevention:** Are destructive and high-cost errors prevented or confirmed appropriately?
8. **Recognition:** Are options and context visible rather than requiring recall?
9. **Efficiency:** Are expert paths, shortcuts, bulk actions, and defaults appropriate?
10. **Content clarity:** Is language concise, concrete, scannable, inclusive, and domain-appropriate?
11. **Accessibility:** Are structure, keyboard, focus, contrast, names, states, and motion accessible?
12. **Responsive fit:** Does the experience work across pointer, touch, narrow, zoomed, and reflowed contexts?
13. **Trust:** Are prices, privacy, permissions, consequences, and data provenance clear?
14. **Aesthetic coherence:** Does visual treatment support the task and product identity?

## Procedure

- Identify the user's likely goal and entry point.
- Walk the primary journey and at least one failure/recovery journey.
- Inspect actual interaction behavior, not only a static capture.
- Record evidence with screenshot/URL/element/step where available.
- Rate severity by user impact, frequency, and recoverability—not personal preference.
- Separate usability defects from taste disagreements.
- Give each finding a specific consequence and actionable correction.
- Avoid speculative claims about users or conversion.
- Recommend a smallest useful correction first; do not redesign everything to fix a local issue.

## Severity

- **Blocker:** user cannot complete a critical task or risks serious harm/data loss.
- **High:** major confusion, inaccessible path, or frequent failure.
- **Medium:** avoidable friction or inconsistency with meaningful impact.
- **Low:** polish or edge-case improvement.

## Output

Use `templates/project/UX_AUDIT.md`. Include task, evidence, severity, user impact, recommendation, verification method, and confidence. Provide an overall assessment but no falsely precise “UX score” without evidence.
