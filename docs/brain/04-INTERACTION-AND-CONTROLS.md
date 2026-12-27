# Interaction design and control behavior

## Every control needs a contract

For every interactive element define:
- user intent and action;
- semantic element and accessible name;
- initial, hover, focus-visible, pressed, selected, disabled, loading, error, and success states as relevant;
- keyboard behavior;
- validation and feedback;
- cancellation, undo, and recovery;
- responsive/touch behavior;
- analytics or confirmation behavior when appropriate.

## Prefer native semantics

Use links for navigation, buttons for actions, labels for form controls, appropriate input types, and native disclosure/dialog semantics when suitable. Do not create a clickable `div` when a button or link is the right element.

## Feedback and system status

Users should know whether an action happened, is processing, failed, or requires more information. A spinner alone is not sufficient for long operations. Use inline feedback near the affected control and a persistent status pattern when the action affects wider application state.

## Forms

- Ask only for information needed now.
- Group fields by user mental model.
- Use specific labels and explain format requirements.
- Preserve input after errors.
- Validate at the right moment; avoid noisy validation before the user has had a chance to act.
- Distinguish required/optional fields.
- Provide actionable errors and associate them programmatically.

## Navigation

Make current location and available next actions understandable. Use breadcrumbs only when hierarchy helps. Avoid navigation systems with duplicate labels or ambiguous active states. On mobile, preserve access to primary tasks without hiding essential navigation behind surprising gestures.

## Destructive/high-consequence actions

Explain consequences before commitment, provide a safe cancel path, consider undo, and avoid ambiguous button labels such as “OK”. Confirmation friction should be proportional to risk.

## State inventory

For each page, inspect initial, populated, empty, loading, error, partial success, permission-restricted, offline, stale data, and destructive states as relevant.
