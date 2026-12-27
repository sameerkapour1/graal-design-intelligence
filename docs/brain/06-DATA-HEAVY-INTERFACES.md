# Data-heavy and enterprise interfaces

## Optimize for decisions, not decoration

Ask what users need to compare, monitor, diagnose, filter, edit, export, or explain. Build the interface around the decision loop.

## Tables and lists

- Align numeric values consistently and use tabular numerals where appropriate.
- Right-align quantities when it improves comparison; keep labels readable.
- Make sort state explicit and announce it accessibly.
- Keep column labels visible and unambiguous.
- Distinguish selection from navigation.
- Support pagination, virtualization, or server-side filtering when dataset size requires it.
- Preserve filter state when users navigate away and back where expected.
- Provide empty, loading, partial, no-results, stale, and error states.
- Avoid color-only encoding of status.

## Dashboards

A dashboard needs a decision model. Establish the few signals that matter, explain metric definitions and time ranges, show freshness, surface anomalies/context, and link to deeper investigation. Avoid adding charts merely to make a dashboard look data-rich.

## Charts

Choose the chart by analytical task:
- comparison across categories: bar/dot plot;
- trend over time: line/area only when continuity and scale are clear;
- distribution: histogram/box plot/density as appropriate;
- relationship: scatter plot;
- composition: stacked bars or part-to-whole chart only when comparison is meaningful.

Provide units, labels, time range, scale, source, and accessible text/table summaries. Avoid misleading truncated axes or visually exaggerated differences. Use direct labeling when practical. Color must be distinguishable and not the only encoding.

## Filters and search

Expose active filters, counts, clear/reset paths, saved views if useful, and feedback when result sets change. Avoid filters that users cannot understand or predict. Explain whether filters combine with AND/OR logic when ambiguity matters.

## Density

Expert users often need compactness and powerful keyboard/bulk operations. Density should be balanced with legibility and clear grouping, not flattened into a sparse marketing style.
