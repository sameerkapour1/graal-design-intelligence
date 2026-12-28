# GRAAL Usage Audit — rep4 (2026-12-28)

Owner question: "I don't even see what GRAAL is using among all the data we gave it."
Short answer: he is right. GRAAL visibly uses a thin compliance slice of the payload.
Most collected data never reaches the build, and what does reach it is mostly
invisible (counts, caps, gates) rather than visible craft (exemplars, assets,
icons, motion, identity).

## Headline numbers

| Layer | Size | Actually used in rep4 |
|---|---:|---|
| Data Collect atlas Wave 1+2 | 237 sources, 11,282 words of capture records | 0 sources opened during builds; only distilled derivatives |
| Distilled recipes (6 files) | 12,961 words | Indirectly, via wired skills |
| Wired skills, latest version per skill (8 skills) | ~18,990 words, 149 headings, ~1,830 numeric tokens | Builders loaded mainly graal-core + ux-review + visual-qa (+ art-direction/motion named in case03 log) |
| Distinct distilled rules/values evidenced in rep4 builds+logs | ~38 distinct rules (see tables) | ≈2% of numeric tokens; generously ~15–25% of the *relevant* rule set per surface |
| Screenshot/QA process | visual-qa skill 1,521 words | Fully used: 3 iterations × 3 cases, shot.py both viewports — the single most-used payload |

Caveat on counting: "distinct rules" is an audit enumeration from run-logs + HTML
evidence, not an instrumented trace. Builders self-report laws applied; HTML was
spot-checked (buttons, aria, focus-visible, reduced-motion, tabular-nums,
transitions, icons, colours). Self-report and HTML agree where checkable.

## Per-case trace: rule → applied? → evidence → visible to owner?

### Case01 dashboard (GRAAL lost rep4)
| Rule/value (source) | Applied | Evidence | Visible? |
|---|---|---|---|
| Content band 380–520 words, ≤14 buttons (band law) | Yes | 399 words, 8 buttons, counted per iteration | No — invisible compliance |
| Mandatory subtraction iteration | Yes | Depot handover panel removed, −49 words | Indirectly (calmer page) |
| Calm density 14px/1.45, secondary 12.5, padding 18, gap 14 | Yes | Log + CSS values | Slightly |
| One accent + semantic colours only (chrome law) | Yes | Teal #0f6b5c + amber peak + red/amber semantic | Yes, as restraint |
| KPI truth: exact numbers + consequence, no invented benchmarks | Yes | Brief numbers, prose consequence, no sparklines | Partly |
| Chart: bars sum to total, peak highlighted, data table toggle | Yes | $48,290 sum, Thu peak amber, toggleable table | Yes |
| Alerts anatomy severity+time+entity+consequence+action | Yes | 3 alerts ≤22 words | Yes |
| Table: status pills in words, never colour alone | Yes | Pills + text | Yes |
| Error state + working retry (state matrix) | Yes | Depot-feed error, retry→recovered | Only if triggered |
| Focus-visible ring, aria-pressed/expanded, chart role=img | Yes | 17 aria attrs in HTML | No (keyboard only) |
| Taste gate 8-dim self-score | Yes | 8.5/10 logged | No |
| Exemplar side-by-side (Stripe/Linear) | Claimed | Text comparison in log; no exemplar images opened | No — gridlines added iter3 is only trace |
| KPI sparklines (Linear/Stripe exemplar) | No | Explicitly traded away for prose | Absence visible |
| Sidebar/app chrome exemplar pattern | No | Single screen, no nav | Absence visible |
| Icon system (Phosphor etc., Wave1 assets) | No | Zero SVG/icons in HTML | Absence visible |
| Motion tokens (Wave2: durations/easing) | No | Zero transitions in HTML | Absence visible |
| Colour 12-step jobs (Radix), type role scale (M3) | No evidence | Ad-hoc hex palette (18 hex values), system font | Generic look |
| Axe/Lighthouse gates | No | Log admits not run | No |

### Case02 checkout (GRAAL won rep4)
| Rule/value | Applied | Evidence | Visible? |
|---|---|---|---|
| Band 380–480 words | Yes | 397 words | No |
| Total-mention cap ≤5 | Yes | 3 visible, 5 DOM spots, counted | Indirectly (less nagging) |
| Total before payment, no new fees, CTA names step+amount | Yes | Log + scripted qty check $27.50→$51.50 | Yes — trust |
| Craft floor: display headline, ≥96px visual, warm identity | Yes | Fraunces, 148px tile, cream/amber/green | **Yes — most visible payload win** |
| No pre-selected payment, qty max 10, 14-day returns, placeholders | Yes | Measured in log | Yes |
| Errors icon+text, retained input, aria-invalid | Yes | Scripted error checks | On error only |
| Subtraction iteration | Yes | FAQ merged, −8 words | Slightly |
| Exemplar side-by-side (Baymard/Shopify) | Claimed | Text gaps in log, no images | No |
| Motion tokens | No | Only `transition:none` reduced-motion guard | Absence |
| Icon system / illustration assets (unDraw etc.) | Barely | 1 inline SVG (lantern); no icon set | Mostly absence |
| State matrix beyond error/review/confirm (modal/toast/select…) | No | Not needed / not built | No |
| Axe/Lighthouse | No | Admitted not run | No |

### Case03 marketing (GRAAL lost rep4, first fed loss)
| Rule/value | Applied | Evidence | Visible? |
|---|---|---|---|
| Novelty budget on one element | Yes | Hero metronome dial is the art | **Yes** |
| 5-second test hero, H1 <10 words, one promise | Yes | "Practise slowly. Progress surely." | Yes |
| Band 350–550, subtraction | Yes | 476→439 words, 8→6 CTAs, 3 elements removed | Indirectly |
| Honest pricing, no fake proof/strikethrough | Yes | $0 / $4 stated once | Yes |
| Contrast AA computed, accent darkened to pass | Yes | 3.77→5.41:1 fix, ratios logged | No |
| Reduced-motion needle stop, ≥44px targets, skip link | Yes | Verified by script | No / on interaction |
| Taste rubric 40/30/20/10 self-score | Yes | 84/100 logged | No |
| Motion skill (durations/easing/springs) | Partial | Needle swings, but no token values cited; 2 transitions both `none!important` guards | Swing yes, system no |
| Exemplar teachers (Land-book/Httpster) | Claimed | Text gaps; conventional 3-card grid kept | No |
| Assets: photography/illustration/font pairing beyond Fraunces+Inter | No | CSS visuals only, font CDN blocked in shots | Absence — page judged on Georgia fallback |
| Icon system | No | Zero SVG icons | Absence |

## Ignored / never-reached payload (the invisible majority)

Entire collected layers with **zero evidenced use** in rep4:
- **Exemplar libraries** (31 Wave1 sources: Mobbin, Refero, Page Flows, Awwwards…): never opened; "side-by-side" is text memory, no screenshots compared. This is the biggest gap — taste was supposed to come from exemplars.
- **Component state matrix** 72 cells: only error/empty/loading/success for a few components used; modal/toast/select/nav/card states untouched.
- **Assets**: Phosphor/Lucide/Heroicons, unDraw/Open Peeps, Unsplash/Pexels, Fontshare — none used. Builds are icon-free, image-free, system/Georgia-fallback typography.
- **Motion recipe**: duration/easing tokens, frequency law, stagger, springs — no transition values in any build.
- **Core systems**: DTCG token pipeline, DESIGN.md export, i18n/RTL logical properties (3 incidental uses case03), container queries (0), MCP/agent-skills compliance — none.
- **Design-system skill** (3,184 words: colour-step jobs, token tiers): palettes are ad-hoc hex, no step-job naming.
- **Accessibility skill** beyond basics: axe/Lighthouse gates admitted not run in all 3 cases; WCAG 2.2 criteria (focus-not-obscured, dragging, redundant entry) not checked.
- **Rival teardown, taste/senior sources, dashboard chart-router** (9 relationships, encoding ranks): chart choice was obvious bar chart; router never exercised.
- **Books/research** (Refactoring UI, Baymard full, Tufte/Few): cite-only in atlas, correctly not copied — but also never converted into visible decisions beyond a few laws.

## Dilution diagnosis

1. **Payload >> working set.** ~19k words of skills + 13k distilled + 11k atlas
   cannot all be active in one build context alongside brief + HTML + screenshots.
   Builders rationally load 3 skills and skim; the rest is dead weight per run.
2. **Duplication.** Same laws repeated across graal-core/ux-review/visual-qa
   (band, subtraction, taste gate in all three). Words inflate, signal doesn't.
3. **No retrieval.** Nothing selects the 30 relevant rules for *this* surface;
   agent must self-select from prose. Recent, loud, countable laws (band, caps)
   win attention; quiet craft (type pairing, icon weight, motion easing) loses.
4. **No exemplars in context.** Taste payload is text about taste. Baseline
   "taste" comes from model priors; GRAAL adds rules but no images to beat priors.
5. **Compliance is countable, craft is not.** Logs prove words/buttons/mentions
   because those are checkable. Nobody counts "identity strength" — so it drifts.
6. **Font/asset environment.** Google Fonts blocked headless → builds judged on
   fallback typography; asset payload cannot show even when specified.

Result: owner sees near-baseline pages with better manners. The data is in the
repo, not in the pixels.

## Fix proposals (ranked)

1. **Retrieval pack per surface (highest leverage).** Pre-build step emits a
   1-page brief-specific pack: ≤40 rules with exact values + 3 exemplar
   screenshots (annotated) + asset picks (icon set, font pair, palette steps).
   Agent builds from pack only; full skills stay reference. Measure pack usage.
2. **Exemplar pack with images.** Capture/annotate 3–5 shipped screens per
   surface (link+annotate, licence-safe), stored as images agents must view
   side-by-side with their screenshot each iteration. Text-only side-by-side banned.
3. **Smaller core.** Split skills into CORE (≤2,000 words: context rules, band,
   craft defaults, QA law) always loaded + modules loaded on demand by surface.
   Delete cross-skill duplication; one home per law.
4. **Visible-craft checklist enforcement.** Ship gate counts visible things:
   icon set used, display font actually rendered in screenshot, ≥1 asset/visual,
   motion token values present in CSS, palette from step jobs. Fail = iterate.
5. **Usage trace in run-log.** Builder must cite rule→evidence lines (like this
   audit) per build; uncited payload = unused, reviewed each rep. Makes usage
   visible to owner by construction.
6. **Fix font rendering in shot.py** (local font files) so typography payload
   can be judged at all.

## Verdict
GRAAL uses its **process data** (QA loop, band, subtraction, trust laws) faithfully
and its **craft/taste/asset data** barely at all. ~38 rules landed of ~19k payload
words. Owner's perception is accurate; fix is retrieval + exemplars + smaller
core, not more collection.
