# AI UI anti-patterns and failure modes

The label “baby TV” is a useful shorthand for an overly cheerful, simplified, rounded, pastel interface that uses decoration instead of product-specific hierarchy. It is not a technical category; treat it as a diagnostic prompt, not a blanket rejection of friendly design.

## Common failure modes

### Visual clichés
- Pastel gradient backgrounds without brand or content rationale.
- Oversized radius on every card, button, input, and container.
- Pill-shaped controls regardless of semantics.
- Glass blur and translucent floating panels used as decoration.
- Glow, ambient blobs, and heavy shadows with no layering need.
- Generic icon sets used as decoration or substitutes for labels.
- Huge hero blocks on task-oriented interfaces.
- Identical 3-column card grids on unrelated product types.

### Structural failures
- Screens generated independently without shared tokens/components.
- A screenshot treated as a complete interaction specification.
- Absolute positioning used where responsive layout rules are needed.
- Empty/loading/error/permission states omitted.
- Tables converted to cards even when users need column comparison.
- Forms split into unnecessary steps or crammed into a modal.
- Responsive breakpoints applied without content-aware behavior.

### Content failures
- Fake metrics, lorem ipsum, generic labels, or fake testimonials.
- Repeated “Get started”, “Learn more”, “Continue” buttons without context.
- Unexplained jargon and vague error messages.
- Short placeholder data that hides real overflow and alignment defects.

### System failures
- Arbitrary raw colors, type sizes, spacing, and radii.
- Duplicate components with slightly different behavior.
- Token names based on one screen rather than semantic intent.
- Multiple skills fighting over the same design document.
- Agent critiques that praise their own implementation without looking at the browser.

## Correction strategy

1. Diagnose whether the problem is product fit, hierarchy, visual direction, component/system, content, implementation, or validation.
2. Choose the smallest useful intervention that addresses the root cause.
3. Re-render and validate the change.
4. Promote the lesson to a reusable rule only if it generalizes and a human approves it.

## Important caveat

A rounded card, pastel color, gradient, glow, or playful icon can be exactly right for a particular product. The defect is not the technique itself; it is using a technique without a reason or letting it override task clarity, accessibility, or brand intent.
