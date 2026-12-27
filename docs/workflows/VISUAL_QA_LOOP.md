# Visual QA and correction loop

1. Start app with deterministic data and fonts where possible.
2. Capture reference state at a known viewport.
3. Inspect page geometry, hierarchy, typography, density, states, responsive behavior, and interaction.
4. Record defects with severity and evidence.
5. Fix one coherent defect group at a time.
6. Capture again at the same viewport/state.
7. Confirm the targeted issue is fixed and no regression was introduced.
8. Expand the sweep to related components and viewports.
9. Run accessibility and interaction checks.
10. Report tested/untested surfaces accurately.

Do not use a pure pixel-difference percentage as the quality score. Dynamic text, antialiasing, font rendering, and legitimate responsive behavior can create differences that are not defects.
