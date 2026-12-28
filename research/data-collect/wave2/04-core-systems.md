# GRAAL Data Collect Wave 2 — 04 Core Systems

Verified live via browser.search 2026-12-28. Capture format: Name | URL | Category | What it teaches | Extraction target | Access | Licence/use | Priority | Pilot metric.
Rule: collect → verify → distil. Link + annotate; copy only where licence allows, with attribution. Paid tools are landscape knowledge, never GRAAL backbone.

## A. Design tokens (DTCG)

| # | Name | URL | Teaches | Extraction target | Access | Licence | Priority | Metric |
|---|---|---|---|---|---|---|---|---|
| 1 | DTCG Format Module 2025.10 (stable) | https://w3c.github.io/cg-reports/design-tokens/CG-FINAL-format-20251028/ | First stable token interchange format (28 Oct 2025): `$value/$type/$description/$extensions/$deprecated`, `{group.token}` aliases, composite types. Community Group report, NOT W3C Standard/Standards Track | GRAAL token file spec: `.tokens.json`, 3-tier primitive→semantic→component, alias rules, name bans (`$ { } .`) | Free | CG report; implement freely, cite | P0 | Token portability |
| 2 | DTCG guide (Design Token Inquiry) | http://designtokeninquiry.com/guides/w3c-design-tokens | 3 modules: Format, Color (14 colour spaces), Resolver (`.resolver.json` sets+modifiers for light/dark/brand/density) | Theming architecture: one value/token/file, resolver combines contexts | Free | Cite-only | P0 | Theme correctness |
| 3 | Style Dictionary | http://designtokeninquiry.com/guides/style-dictionary | Token compiler: DTCG in → CSS/JS/iOS/Android out; v4+ DTCG, v5 2025.10 support WIP, resolver not built-in; Node 22+ for v5 | GRAAL build pipeline default; custom format emitting agent-readable token sheet | Free | Apache-2.0 | P0 | Tokens→code |
| 4 | Tokens Studio for Figma | https://github.com/tokens-studio/figma-plugin | Tokens in Figma beyond native types (radius/spacing), JSON sync to GitHub; default legacy format, must switch to DTCG; themes/multi-file/branch = paid | Figma↔repo bridge recipe + format-switch warning | Free core, paid advanced | MIT (plugin) | P1 | Designer sync |
| 5 | Figma Variables & modes | https://help.figma.com/hc/en-us/articles/15343816063383-Modes-for-variables/?ref=figarc.com | Collections, modes (light/dark/density), aliasing, DTCG JSON import/export; import limits (px only, supported types only); extra modes need paid plan | Mode architecture mirror of resolver; Figma Free limits encoded | Free tier limited | Proprietary; cite | P1 | Theme parity |
| 6 | Penpot | https://opensourcefinder.dev/guides/penpot-review/ | Open-source Figma alternative: native tokens, CSS Grid/Flex, SVG/JSON, self-host full product, MCP server | Free/open design-tool backbone option; agent-readable files | Free hosted/self-host | MPL-2.0 | P1 | No lock-in |

## B. Accessibility (WCAG 2.2 / 3, APCA)

| # | Name | URL | Teaches | Extraction target | Access | Licence | Priority | Metric |
|---|---|---|---|---|---|---|---|---|
| 7 | WCAG 2.2 (current Recommendation, 5 Oct 2023) | https://attestweb.com/guides/wcag-2-2 | 9 new criteria; AA set: 2.4.11 focus not obscured, 2.5.7 dragging alternative, 2.5.8 target ≥24×24, 3.3.8 accessible auth; A: 3.2.6 consistent help, 3.3.7 redundant entry; 4.1.1 removed | GRAAL a11y gate checklist v2.2 AA; checkout redundant-entry + auth rules | Free | W3C; cite | P0 | A11y pass |
| 8 | WCAG 3.0 Working Draft | https://www.acquia.com/blog/wcag-3 | Draft only, years from final; new structure/conformance; contrast algorithm TBD, APCA not named in Sep 2026 draft | Watchlist only — never gate on draft; design for 2.2 AA | Free | W3C draft; cite | P2 | Future-proof |
| 9 | APCA in a Nutshell | https://git.apcacontrast.com/documentation/APCA_in_a_Nutshell.html | Perceptual Lc: 90 preferred body, 75 min body, 60 content, 45 headlines, 30 spot, 15 invisibility; polarity/size/weight aware | Advisory contrast layer beside WCAG 2 ratios (4.5:1 floor stays law) | Free | Cite; check algorithm licence before embedding code | P0 | Readability |
| 10 | axe-core (Deque) | https://www.deque.com/axe/axe-core/ | Automated WCAG 2.0–2.2 A/AA/AAA rules engine, wrappers Playwright/Puppeteer; catches only DOM-decidable subset | CI gate: 0 critical/serious + manual-judgement list axe cannot decide | Free | MPL-2.0 | P0 | A11y automation |

## C. i18n / RTL

| # | Name | URL | Teaches | Extraction target | Access | Licence | Priority | Metric |
|---|---|---|---|---|---|---|---|---|
| 11 | CSS logical properties (RTL guide) | https://www.lgtranslate.com/articles/rtl-languages-web-guide | `lang`+`dir=rtl`, margin-inline-start/text-align:start/inset-inline-end, mirror only directional icons, bidi mixed content (numbers/URLs/brands) | GRAAL CSS law: logical properties only, physical = defect; icon mirroring table | Free | Cite-only | P0 | RTL correctness |
| 12 | W3C i18n authoring techniques | http://www.w3.org/International/geo/html-tech/outline/html-authoring-outline.html | Declare language, mark language changes, UTF-8, avoid left/right constructs (old but foundational) | i18n checklist: lang/dir/charset/hreflang/no concatenation/no text-in-images | Free | W3C; cite | P1 | i18n readiness |
| 13 | i18n agent skill (profpowell) | https://skillmd.com/skills/profpowell/i18n | Skill-shaped i18n checklist incl. BCP47, `<time datetime>`, translate attr | Template for GRAAL i18n skill payload structure | Free | Check before copying | P2 | Skill craft |

## D. Responsive / container queries / fluid

| # | Name | URL | Teaches | Extraction target | Access | Licence | Priority | Metric |
|---|---|---|---|---|---|---|---|---|
| 14 | CSS container queries guide | https://csstoolkit.net/blog/css-container-queries-guide/ | Size queries Baseline widely available (Chrome 105/Firefox 110/Safari 16, Feb 2023); style queries newer (2026), scroll-state Chromium-only; cqi units; container styles descendants only | Component-responsive law: container for components, media for page/user prefs; wrapper pattern | Free | Cite-only | P0 | Component adaptivity |
| 15 | Container queries for cards (measured) | https://ecomlabs.dev/blog/css-container-queries-cards | Tested card at 240/480/720 slots; `@container (min-width:24rem)` | Worked exemplar recipe + slot test method for QA pack | Free | Cite-only | P1 | Card quality |
| 16 | Utopia fluid type/space | https://claudeskills.club/skills/utopia-fluid-scales-by-majiayu000 | Two modular scales (320→1500), clamp() interpolation, ratios 1.2/1.25/1.333, one-up space pairs | Fluid token generation recipe; slope/intercept math; max≤2.5×min zoom rule | Free | Cite; method free | P0 | Fluid scales |
| 17 | Fluid type & spacing codex | https://github.com/eneryleen/ai-web-design-codex/blob/HEAD/02-responsive-adaptive/fluid-type-and-spacing.md | WCAG reflow 1.4.10 traps, test intermediate widths + zoom, don't assume 1rem=16px | QA matrix additions: 400% zoom, mid-widths | Free | Check repo licence | P1 | Reflow pass |

## E. Design engineering

| # | Name | URL | Teaches | Extraction target | Access | Licence | Priority | Metric |
|---|---|---|---|---|---|---|---|---|
| 18 | Storybook | https://companyview.io/software/storybook/summary | Component workshop: stories = states, CSF, Autodocs/MDX, a11y/interaction addons, MCP for agents; weight/config cost | State-matrix executable form: every GRAAL component state = story; agent reads manifest | Free | MIT | P0 | State coverage |
| 19 | Chromatic | https://dev.to/kiyoru365/argos-ci-vs-chromatic-vs-cypress-cloud-december-2026-free-visual-regression-frontend-testing-15ee | Free 5,000 billed snapshots/mo Chrome-only, TurboSnap 0.2/copy, pauses at cap; Starter $179 | Optional review UI only; snapshot budgeting math (tests×builds×browsers×modes) | Free tier, paid scale | Proprietary SaaS | P1 | Visual regression |
| 20 | Argos | https://visualci.com/compare/argos/ | Open-source visual testing, local capture in real browser, Hobby 5,000 screenshots/mo free commercial, Pro $100 flat | Free-first alternative to Chromatic; self-host path | Free tier | MIT platform | P1 | Visual regression |

## F. AI design tools landscape

| # | Name | URL | Teaches | Extraction target | Access | Licence | Priority | Metric |
|---|---|---|---|---|---|---|---|---|
| 21 | AI design tools tiers test | https://medium.com/@PedalsUp/best-ai-design-tools-a-real-ux-ui-test-95d5cce6a5b0 | 3 tiers: generative UI / code-first (v0, Lovable, Bolt) / in-tool acceleration (Figma AI); consistency = former fatal flaw | GRAAL positioning map: intelligence layer across tiers, not another generator | Free read | Cite-only | P1 | Positioning |
| 22 | AI design generation pricing verified | https://www.softforja.com/blog/best-ai-design-generation-software-for-developers/ | v0 free $5 credits→$30/user; Lovable/Bolt $25; Google Stitch (ex-Galileo) free beta, Figma+code export | Competitor price/feature table; free-beta traps (Stitch) | Paid tools | Proprietary | P2 | Landscape |
| 23 | UX/UI AI skills landscape scan | https://github.com/jfivelabs/ux-design/issues/8 | Agent skills vs standalone tools taxonomy, links verified | Discovery method + category map | Free | Check licence | P2 | Discovery |
| 24 | DESIGN.md format (Google Labs) | https://better-design.com/blog/design-md | YAML tokens + prose rationale, 10 sections, alpha spec, lint CLI, DTCG export; 99/134 community files failed lint | GRAAL export target: emit DESIGN.md per project; lint gate; tokens normative/prose context law | Free | Apache-2.0 spec/CLI | P0 | Agent context |
| 25 | MCP for design systems | https://www.pegasusdesignsystem.com/blog/ai-design-systems-mcp | MCP open standard (AAIF/Linux Foundation); Figma/Storybook/shadcn servers; agent needs components/props/variants/tokens/rules | GRAAL MCP server spec: lookup component/token/rule mid-task; consent/trust rules | Free | Apache-2.0/CC-BY docs | P0 | Agent integration |

## G. Agent skills repos — hidden gems / competitors

| # | Name | URL | Teaches | Extraction target | Access | Licence | Priority | Metric |
|---|---|---|---|---|---|---|---|---|
| 26 | Agent Skills open standard | https://claudeskillshunt.com/guides/agent-skills-open-standard | SKILL.md folder spec: name≤64, description≤1024, scripts/references/assets; AAIF stewardship; 40+ tools | GRAAL packaging compliance + validator use; progressive disclosure | Free | Apache-2.0 code/CC-BY docs | P0 | Portability |
| 27 | Anthropic frontend-design skill | https://aiagentduo.com/add-ons/frontend-design-skill/ | Single-file anti-generic direction skill; per-folder Apache-2.0 (repo has no root licence; doc skills source-available) | Benchmark rival #1: study structure, beat with payload+QA; licence-per-folder warning | Free | Apache-2.0 (folder) | P0 | Rival quality |
| 28 | Impeccable (pbakaus) | https://skillsdocs.com/pbakaus/impeccable | 20+ design commands (critique/audit/polish/bolder), 62-rule deterministic slop detector, no LLM/API key; started from frontend-design | Rival #2 + detector concept: GRAAL anti-pattern linter spec | Free | Apache-2.0 | P0 | Slop detection |
| 29 | UI UX Pro Max skill | https://marktis.com/tools/ui-ux-pro-max/ | Searchable CSV design DB (styles/palettes/pairings/rules) + Python BM25 generator, DTCG token export, MASTER.md persist; paid Premium upsell | Rival #3: retrieval-over-prompt architecture lesson; data quality caveat | Free core | MIT | P0 | Retrieval design |
| 30 | Awesome AI tools for UI | https://github.com/maxbogo/awesome-ai-tools-for-ui | Curated skills/apps/MCP/design tools index (67 tools): Taste Skill, Refactoring UI skill, Emil Kowalski skills, shadcn skills | Discovery queue for Wave 3/4; vet each licence before use | Free | Check per entry | P1 | Discovery |
| 31 | Awesome design agent skills | https://github.com/frankxai/awesome-design-agent-skills | Ranked packs, "install few, don't bulk-install", skill safety scanning | Curation doctrine: earned skills, eval-before-install | Free | CC0-1.0 list | P1 | Curation |
| 32 | Awesome AI design skills (LinklyAI) | https://github.com/LinklyAI/awesome-ai-design-skills | 11 categories, live demos before install, weekly updates | Demo-before-adopt evaluation method | Free | CC0-1.0 list | P2 | Evaluation |

## Distillation queue (P0 first)
1. Token spec: DTCG 2025.10 three-tier + resolver theming + Style Dictionary pipeline + DESIGN.md export.
2. A11y gate v2: WCAG 2.2 AA checklist + APCA advisory + axe CI + manual-judgement list.
3. CSS laws: logical properties, container-query components, Utopia fluid tokens.
4. Packaging: Agent Skills compliance, MCP server spec, Storybook state stories.
5. Rival teardown: frontend-design vs Impeccable vs UI UX Pro Max — what GRAAL must beat, detector concept.

## Honest limits
- DTCG stable ≠ W3C Standard; Style Dictionary 2025.10/resolver support incomplete — pin versions, test round-trip.
- WCAG 3/APCA not normative; laws cite 2.2. APCA code licence must be checked before embedding.
- Figma modes/Tokens Studio advanced/Chromatic scale are paid — encode limits, never depend.
- Rival star counts/prices move fast; re-verify before citing publicly. Awesome lists are discovery, not endorsement; per-entry licence check mandatory.
