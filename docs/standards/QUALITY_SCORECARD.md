# GRAAL quality scorecard

Use this as a structured review aid, not an objective design-quality measurement. Score each relevant dimension from 0–4 and attach evidence. `N/A` requires a reason. Do not average away a blocker.

| Dimension | 0 — broken | 1 — weak | 2 — adequate | 3 — strong | 4 — exceptional |
|---|---|---|---|---|---|
| Product/task fit | Primary task blocked | Major mismatch | Core task possible | Clear and efficient | Anticipates real context and recovery |
| Hierarchy | No clear priority | Competing signals | Understandable | Strong scan/read path | Effortless prioritization across states |
| Visual direction | Generic/incoherent | Inconsistent | Appropriate but plain | Intentional and coherent | Distinctive and product-specific |
| Typography | Unreadable/broken | Weak hierarchy | Legible | Excellent role/scale system | Precise, expressive, robust |
| Layout/density | Clipped or chaotic | Poor grouping | Functional | Clear spatial logic | Highly efficient without sacrificing clarity |
| Design-system integrity | Uncontrolled drift | Many arbitrary values | Mostly consistent | Reuses tokens/components | System is clear, extensible, and audited |
| Interaction | Core actions fail | Unclear states | Works for happy path | Feedback/recovery complete | Predictable, efficient, resilient |
| Responsive | Broken on target sizes | Major overflow | Functional | Adapted to tasks | Carefully optimized across contexts |
| Accessibility | Critical barriers | Multiple serious issues | Basic checks pass | Good manual/automated coverage | Strong inclusive behavior, thoroughly validated |
| Content | Misleading/placeholder | Ambiguous | Understandable | Specific and helpful | Clear, consistent, context-sensitive |
| Performance | Unusable | Noticeable issues | Acceptable | Fast and stable | Measured and optimized |
| Validation | Not run | Source-only review | Limited checks | Real browser and tests | Broad, reproducible, multi-modal verification |

## Gate rules

- Any `0` in task fit, interaction, responsive behavior, or accessibility requires a blocker or explicit risk acceptance before release.
- A critical accessibility or data-loss defect cannot be compensated for by high visual scores.
- A `4` requires evidence and comparison against an appropriate baseline, not confidence alone.
- Missing evidence means `Unknown`, not `4`.

## Report format

```md
| Dimension | Score | Evidence | Defect/follow-up |
|---|---:|---|---|
| Product/task fit |  |  |  |
| Hierarchy |  |  |  |
| Visual direction |  |  |  |
| Typography |  |  |  |
| Layout/density |  |  |  |
| Design system |  |  |  |
| Interaction |  |  |  |
| Responsive |  |  |  |
| Accessibility |  |  |  |
| Content |  |  |  |
| Performance |  |  |  |
| Validation |  |  |  |
```
