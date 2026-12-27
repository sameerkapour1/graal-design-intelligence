# Selecting interface patterns

Patterns are solutions to recurring user problems. They are not components to paste into every product.

## Navigation patterns

Choose global navigation, local navigation, tabs, breadcrumbs, back links, or step navigation based on information hierarchy, task sequence, and user orientation. Tabs are for peer views within the same context, not a substitute for unrelated navigation. Step navigation is useful only when users benefit from a defined sequence and can understand progress and recovery.

## Search and filtering

Use global search when users search across objects or content. Use local filtering when users refine a known result set. Expose applied filters and clear/reset behavior. Preserve state when expected. Explain result count and empty results. Avoid complex filter builders unless the domain and user expertise justify them.

## Dialogs and overlays

Use a dialog for a focused interruption or short task that benefits from preserving context. Do not put long multi-step journeys into a small modal simply to avoid a new page. Manage focus, escape/cancel behavior, scroll containment, and focus restoration.

## Drawers and split views

Use a side panel when users need contextual detail without losing the list or work surface. Ensure narrow-screen behavior is designed, not forced into a cramped overlay.

## Onboarding

Teach only what users need at the moment. Use progressive disclosure and useful defaults. Avoid blocking tours that explain obvious controls. Allow dismissal and re-entry where appropriate. Make first-run empty states actionable.

## Forms and multi-step tasks

Use a single page when the request is short and scannable. Split into steps when grouping, user decision-making, validation, or risk makes it easier. Show progress and allow review/editing where appropriate. Preserve data on errors and exits when safe.

## Feedback

Use inline validation for field-specific issues, a summary for multiple errors, toast/snackbar for brief non-blocking updates, and persistent banners for important status. Do not use transient toast messages as the only record of a consequential change.

## Cards

Cards are suitable for independently meaningful objects, summaries with a clear navigation/action, or content that benefits from a visible boundary. Avoid wrapping every section in a card. Use spacing and dividers where they communicate structure more cleanly.

## Data tables

Use tables when users compare attributes across items. Keep row/column relationships understandable at zoom and narrow sizes. On small screens, prefer a deliberate adaptation (horizontal scroll with context, prioritized columns, or detail drill-down) over shrinking text until unusable.
