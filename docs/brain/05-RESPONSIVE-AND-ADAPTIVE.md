# Responsive and adaptive design

Responsive design is not a desktop screenshot shrunk down. It is a deliberate reallocation of hierarchy, navigation, interaction, and content as the user's available space and input modality change.

## Define behavior, not just breakpoints

For each major layout, decide:
- which columns collapse or reorder;
- what becomes sticky or non-sticky;
- what content is prioritized, summarized, or progressively disclosed;
- whether tables scroll, reflow, or switch representation;
- how navigation changes;
- how controls expand for touch;
- how dialogs and menus fit narrow screens;
- how text wraps and images crop;
- how keyboard focus and virtual keyboards interact with the layout.

## Test dimensions

Test supported widths, not only named devices. Include intermediate widths where navigation or grids may fail. Test zoom, dynamic text, long localization strings, browser text scaling, orientation, and content overflow.

## Reflow and overflow

Do not hide essential content or actions to avoid overflow. Avoid fixed-height containers that clip text. Use horizontal scrolling only where it is genuinely appropriate (e.g. a wide data table) and make it perceivable and operable. Ensure sticky headers/footers do not cover focused controls.

## Touch

Use target sizes and spacing appropriate to the applicable accessibility requirements and platform. Do not rely on hover for core functionality. Keep drag-only interactions complemented by buttons or keyboard operations.
