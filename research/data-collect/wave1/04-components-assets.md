# GRAAL Data Collect Wave 1 — 04 Component Craft + Assets (free/open)

Date verified: 2026-12-28 (live web search; licence summaries cross-checked Dec 2026 sources).
Scope: component systems, headless primitives, icons, fonts, illustration/photo, motion.
Rule: free/open first; paid/closed noted as limits, never backbone. Keep licence notices in distributed code.
Pilot surfaces: dashboard (01), checkout (02), marketing (03). Pilot metric = rubric dimension it should move.

## Capture records

| Name | URL verified | What teaches/provides | Extraction target | Access | Licence | Priority | Pilot metric |
|---|---|---|---|---|---|---|---|
| shadcn/ui | https://ui.shadcn.com/docs | Copy-in React components, thoughtful defaults, variants (cva), blocks, registry model | Component recipes + state styling + token pairs (surface/foreground); registry pattern for GRAAL skills | Free, no login | MIT | P0 | All: consistency, deliverable quality |
| Radix Primitives | https://www.radix-ui.com/primitives | Unstyled accessible behaviour: focus trap, keyboard, ARIA patterns, data-state | Interaction contracts per widget; keyboard/focus checklists | Free npm | MIT | P0 | Accessibility, usability |
| Base UI | https://base-ui.com | Newer unstyled primitives (Radix/Floating/MUI creators); shadcn default base | Modern primitive APIs, combobox etc.; successor patterns | Free npm | MIT | P0 | Accessibility, usability |
| React Aria Components | https://react-spectrum.adobe.com/react-aria | Deepest a11y + i18n, date/table/drag-drop, screen-reader tested | A11y depth bar, i18n/formatting, complex widget behaviour | Free npm | Apache-2.0 | P0 | Accessibility (checkout forms) |
| Headless UI | https://headlessui.com | Small Tailwind-paired unstyled set (menu/listbox/combobox/dialog/tabs) | Minimal primitive set + Tailwind styling examples | Free npm | MIT | P1 | Usability |
| Ark UI | https://ark-ui.com | Headless state-machine components React/Vue/Svelte/Solid (Zag.js) | Cross-framework state models | Free npm | MIT | P2 | Consistency |
| GitHub Primer | https://primer.style | Dense product system: 14px body, 32px controls, 6px radius, borders>shadows, functional tokens, 9+ themes incl colourblind/high-contrast | Concrete values: spacing 4-base, type scale, token architecture, dark themes | Free docs/npm | MIT (Mona Sans OFL) | P0 | Dashboard hierarchy/density |
| IBM Carbon | https://github.com/carbon-design-system/carbon | Enterprise system: 2x grid, 8px spacing, data tables, charts, 4 themes, icons/pictograms/motion curves | Data-heavy patterns, table craft, motion curves, token packages | Free monorepo | Apache-2.0 (IBM brand excluded) | P0 | Dashboard data viz/tables |
| MUI Material UI | https://mui.com/material-ui | Material Design React, theme object, 40+ components; MUI X data grid/charts | Theming system, data-grid patterns (community tier) | Free core; MUI X Pro/Premium paid | MIT core; commercial X tiers | P1 | Dashboard, consistency |
| Chakra UI | https://chakra-ui.com | Style props, token config, recipes/variants (v3 on Ark UI) | Recipe/variant system, semantic tokens | Free core; Pro blocks paid | MIT core | P1 | Consistency, speed |
| Mantine | https://mantine.dev | 120+ components + 70 hooks, forms/dates/charts, free premade sections | Breadth checklist, hooks patterns, section exemplars | Free, no paid tier | MIT | P1 | Completeness |
| Ant Design | https://ant.design | Enterprise dense admin: tables/forms/filters, token theming | Dense console patterns, form/table craft | Free | MIT | P1 | Dashboard density |
| daisyUI | https://daisyui.com | Tailwind semantic classes (btn/card/modal), 35 themes, pure CSS no JS | Theme system, class-name component taxonomy | Free plugin; templates paid | MIT | P2 | Marketing speed/themes |
| Tailwind CSS | https://tailwindcss.com | Utility-first engine, design tokens in CSS | Utility/token vocabulary GRAAL outputs should target | Free | MIT | P0 | Deliverable quality |
| Tailwind UI / Tailwind Plus | https://tailwindcss.com/plus | 500+ blocks, templates, Catalyst kit — LIMIT: paid proprietary, sign-ups closed Sep 2026 (Shopify), no redistribution/rival kits | Reference only for block taxonomy; DO NOT copy/redistribute; not backbone | Paid, closed to new customers | Proprietary per-seat | P3 (avoid) | None — exclusion record |
| Phosphor Icons | https://phosphoricons.com | ~1,512 icons × 6 weights (thin→fill, duotone); FIDALA-locked set | Weight-as-emphasis system, duotone usage rules | Free SVG/packages | MIT | P0 | Distinctiveness, consistency |
| Lucide | https://lucide.dev | ~2,100 outline icons, 24px grid, adjustable stroke; shadcn default | Default product icon rules, stroke consistency | Free | ISC (Feather-derived MIT) | P0 | Consistency |
| Heroicons | https://heroicons.com | ~324 icons outline/solid/mini/micro, Tailwind team | Size-specific icon design (16/20/24) | Free | MIT | P1 | Polish at small sizes |
| Tabler Icons | https://tabler.io/icons | 5,000+ outline/filled, largest MIT set | Coverage fallback, dashboard glyphs | Free | MIT | P1 | Completeness |
| Material Symbols | https://fonts.google.com/icons | Variable icon font: weight/fill/grade/optical size axes | Variable-axis icon system, optical sizing | Free | Apache-2.0 | P1 | Responsive polish |
| Google Fonts | https://fonts.google.com | 1,800+ families, variable fonts, self-hostable | Curated pairings + type scales per surface; subsetting workflow | Free | Mostly SIL OFL 1.1 (some Apache/Ubuntu); reserved names on modify | P0 | Typography/hierarchy |
| Fontshare | https://www.fontshare.com | Foundry-grade free families (Satoshi, Clash Display, General Sans) | Display/brand voice pairings for marketing | Free | Split: open families OFL; closed ITF Free Font Licence — commercial OK, NO subset/convert/redistribute files | P0 | Marketing distinctiveness |
| Fontsource | https://fontsource.org | npm packages to self-host open fonts, no CDN | Self-hosting/performance recipe (low-end Android) | Free npm | Per-font licence (mostly OFL) | P1 | Performance, deliverable |
| unDraw | https://undraw.co | Recolourable flat SVG scenes, empty states | Empty-state/onboarding illustration usage + recolour rules | Free download | Own licence: commercial, no credit; NO pack redistribution/competing service/AI training | P1 | Empty states, marketing |
| Open Peeps | https://www.openpeeps.com | Hand-drawn mix-match people | Character system for warm brands | Free | CC0 | P1 | Marketing warmth |
| Humaaans | https://www.humaaans.com | Mix-match flat people, Figma/Sketch libs | Diverse character composition | Free | CC0 | P2 | Onboarding |
| Open Doodles | https://www.opendoodles.com | Hand-drawn doodle set | Playful accent illustrations | Free | CC0 | P2 | Distinctiveness |
| Unsplash | https://unsplash.com | High-quality editorial photos | Photo direction/cropping exemplars for marketing | Free tier; Unsplash+ paid separate | Unsplash Licence: commercial, no credit; no unmodified resale/competing service; people/brands not cleared | P1 | Marketing imagery |
| Pexels | https://www.pexels.com | Photos + free stock video | Imagery + video backgrounds | Free, no paid tier | Pexels Licence: commercial, no credit; no standalone resale/endorsement/trademark use | P1 | Marketing imagery |
| Pixabay | https://pixabay.com | Photos/illustrations/vectors | Backup imagery pool | Free | Pixabay Content Licence: commercial, no credit; standalone limits | P2 | Imagery |
| Motion (ex Framer Motion) | https://motion.dev | Declarative UI animation: layout, exit, springs, gestures | Micro-interaction recipes, spring values, reduced-motion | Free core; Motion+ paid extras | MIT | P0 | Usability, polish |
| GSAP | https://gsap.com | Timeline/scroll/SVG animation, all plugins now free | Scroll/marketing animation patterns — caution: not open source | Free commercial | Proprietary no-charge licence; no Webflow-competing builder; revocable on breach | P2 | Marketing motion |
| LottieFiles / dotLottie | https://lottiefiles.com | Lightweight vector animation format/player | Empty-state/success animation assets (per-asset licence check) | Free + paid assets | Player open; assets vary per file | P2 | Delight, confirmation states |

Count: 33 sources (32 usable + 1 exclusion record Tailwind Plus).

## Key limits GRAAL must encode
- Tailwind Plus: paid, closed sign-ups, redistribution banned — never a GRAAL backbone or copy source.
- MUI X Pro/Premium, Chakra Pro: paid tiers; core MIT only.
- Fontshare closed families: use commercially but cannot subset/convert/share files — performance workflow differs from Google Fonts OFL.
- unDraw: cannot compile packs, build competing service, or train AI on files — GRAAL may recommend/use in end products, not ingest as corpus.
- Stock photos: licence covers copyright only; identifiable people/brands/trademarks not cleared; no standalone resale.
- GSAP: free ≠ open; proprietary licence with competitor restriction.
- Icons/fonts: keep licence notices; OFL modified fonts need renaming if reserved name.

## Distillation targets (next step, not collection)
1. Component state matrix (default/hover/focus/active/disabled/loading/error/empty) from shadcn+Primer+Carbon.
2. Concrete value sheets: Primer density, Carbon spacing/motion, type scales from Google/Fontshare pairings.
3. Icon rule sheet: one set per product, weight/size rules (Phosphor vs Lucide decision tree).
4. Asset decision tree: illustration vs photo vs none, per surface + licence gate.
5. Motion recipes: duration/easing/spring values + reduced-motion fallbacks (Motion + Carbon curves).
