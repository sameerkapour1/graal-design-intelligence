# Data visualization and analytical UI

## Begin with the question

Before selecting a chart, state the decision or comparison the user needs to make. A chart type is not a decorative component.

## Match chart to analytical task

- Trend over ordered time: line chart; avoid implying continuity for unordered categories.
- Compare values by category: sorted bar or dot plot.
- Compare composition across a small number of categories: stacked bar or part-to-whole chart only when comparisons remain readable.
- Distribution: histogram, box plot, violin/density as appropriate to audience and data.
- Relationship/correlation: scatter plot; explain axes and any aggregation.
- Geography: map only when location is analytically meaningful; otherwise prefer ranked lists or bars.
- Flow: sankey or flow diagram only if paths and quantities are central and the diagram remains readable.

## Honest encoding

- Label axes, units, time ranges, denominators, and source.
- Do not truncate axes in ways that exaggerate differences unless the scale is explicitly justified and clearly signaled.
- Use consistent scales when comparing panels.
- Avoid 3D effects that distort perception.
- Avoid pie charts with many slices or tiny differences.
- Do not use red/green alone to express positive/negative or status.
- Use direct labels, patterns, or text summaries as needed.
- Make missing, null, suppressed, estimated, and zero values distinct.
- Explain aggregation, filters, and stale data.

## Accessibility

Provide a text/table alternative for important values and trends. Ensure keyboard access for interactive charts, accessible names, sufficient contrast, and non-color encodings. Do not assume screen readers can understand the chart's visual structure without a summary.

## Dashboard discipline

A dashboard should answer a small number of high-value questions. Show freshness and context. Provide drill-down from summary signals to evidence. Do not add charts solely to fill empty space.
