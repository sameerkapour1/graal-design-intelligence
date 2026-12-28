# GRAAL Complete Diagnosis Report

**Date:** 2026-12-28
**Subject:** GRAAL v0.1.0 — Open Design Intelligence for AI Agents
**Owner vision:** the greatest all-in-one UI/UX toolkit ever, taking designs from baby level to top-class finish rivalling top senior human UI/UX designers.
**Evidence base:** blinded pilot (baseline vs GRAAL, 3 cases, first repetitions), owner blind votes and comments, GRAAL source inspection (brain docs, skills, workflows, resource atlas, CLI), pilot run logs.
**Labels used throughout:** **[Observed]** = directly seen in evidence. **[Inferred]** = reasoned conclusion from evidence. **[Unknown]** = not yet knowable; needs data.

---

## 1. Executive verdict

GRAAL v0.1.0 is a well-organised, honest, well-governed **foundation** — and it does not yet make designs better in general. **[Observed]** In blinded pilot pairs, GRAAL lost the dashboard, won the checkout, and lost the marketing page: **GRAAL 1 — Baseline 2**. The owner, judging blind, also said the interfaces were "way too weak" and "not the absolute best version possible." So GRAAL currently fails on two bars at once: the *relative* bar (beat the same agent without GRAAL) and the *absolute* bar (deliverable, top-class finish).

The core diagnosis in one sentence: **GRAAL was fed text rules about design, but senior design quality is mostly visual taste, concrete values, component craft, and seeing-and-fixing your own output — and GRAAL contains almost none of those four things in usable form.** Collection did not become intelligence. The library grew; the judgement did not.

This is not a death verdict. The checkout win shows GRAAL's thinking *can* help where its strengths match the problem (trust, money honesty, error recovery). The architecture, governance, honesty culture, and benchmark system built around GRAAL are genuinely good and rare. What is missing is the *food*: exemplars, concrete craft systems, assets, and a working see-and-fix loop. Those are buildable. But until they exist and are proven in a re-pilot, no claim that GRAAL helps — and certainly no claim that it rivals senior designers — is earned.

## 2. What GRAAL is / isn't

**What GRAAL is [Observed]:**
- 10 agent skills (graal-core, product-discovery, design-research, art-direction, design-system, ui-implementation, ux-review, visual-qa, accessibility, motion), each roughly 270–810 words.
- 16 design-brain topics, each roughly 140–450 words (about 4,300 words total for the whole brain).
- 7 workflow guides, 6 prompts, project templates, a DTCG-direction token example, and a dependency-free Python CLI (init, install-skills, doctor, validate-tokens, validate-skills, audit, scorecard; 431 lines).
- A resource atlas (1,934 words, ~66 links) pointing at external tools and references.
- Total Markdown across the whole project: about 18,700 words — and the single biggest file is the resource atlas, a list of links.

**What GRAAL isn't [Observed/Inferred]:**
- Not a trained model, not an autonomous designer, not a guarantee of quality. (GRAAL's own docs say this honestly — a strength.)
- Not a visual knowledge base: it contains **zero exemplar screens**, zero annotated reference designs, zero good-vs-weak comparison pairs.
- Not a craft system: it contains almost no concrete values, recipes, measurements, or component specifications an agent can copy and adapt.
- Not a working visual QA system: the loop is described in 118 words; no screenshot tooling exists in the CLI; in the pilot, no GRAAL run actually looked at its own output.
- Not yet validated: before this pilot, "quality" was asserted by construction, never measured against a baseline.

Plain-language summary: GRAAL is a **rulebook and a filing system** for design work. It is not yet a **trained eye**.

## 3. What was good

Credit where due — these are real assets to keep:

1. **Honesty culture [Observed].** GRAAL's docs refuse to overclaim: DTCG is noted as a Community Group spec, WCAG is a target not a conformance claim, limitations are logged in every pilot run. Most AI design tools hype; GRAAL doesn't. This is its brand moat.
2. **Governance and recovery system [Observed].** Charter, state, roadmap, decisions log, work queue, session protocol, branch+PR discipline, frozen v0.1.0 tag at a verified commit. After the ChatGPT perturbations, this system is exactly what stopped panic from becoming damage.
3. **Benchmark protocol [Observed].** Paired arms, blinded X/Y, randomised sides, frozen briefs, "try to prove GRAAL does NOT help." This is how the truth in this report was obtained at all. Many funded products never test themselves this honestly.
4. **Trust/money thinking [Observed].** The checkout win was real: money-anxiety-first discovery, "$0 today" timing honesty, confirm button restating amount+method, free-cancellation clarity. GRAAL's product-discovery + content/microcopy instincts added judgement the baseline had less of.
5. **Accessibility and states discipline [Observed].** Every GRAAL run: text-labelled status (never colour-only), focus management, aria-live, empty/loading/error states, reduced-motion, 44px targets, computed contrast in the marketing run. Baseline did much of this too, but GRAAL made it systematic.
6. **Anti-dark-pattern stance [Observed].** No fake scarcity, no pre-ticked add-ons, no invented testimonials — enforced in every run.
7. **Free/local-first architecture [Observed].** No required paid tools; Python standard library; MIT. Correct for the owner's reality and for open-source adoption.
8. **Structure [Observed].** Skills/brain/workflows/templates/atlas is a sensible skeleton. The skeleton is not the problem; the flesh is missing.

## 4. What was bad

1. **The brain is thin [Observed].** 16 topics averaging ~270 words each. Typography: 256 words, no type scale values, no font pairings, no sizes, no examples. Colour: 253 words. Quality and taste: 185 words. Motion: 143 words. A senior designer's knowledge of typography alone fills books; GRAAL gives a checklist. Checklists produce compliance, not excellence.
2. **No exemplars anywhere [Observed].** Not one reference screen, annotated or otherwise. The agent is told "avoid generic" but never shown what top-class actually looks like for a dashboard, checkout, or marketing page.
3. **Visual QA exists only as text [Observed].** The workflow doc is a 10-step list. The CLI has no screenshot, render, or inspection command. In all three pilot runs, the GRAAL arm "critiqued" by reasoning about CSS, never by seeing pixels. The single most senior-like behaviour — look at your work, compare, fix — never happened.
4. **One recipe for every surface [Observed].** Warm paper + ink + amber/rust accent + mono numerals + anti-generic stance appeared in all three GRAAL outputs. Dashboard, checkout, and marketing got the same personality. That is a template wearing anti-template clothing.
5. **Features instead of finish [Observed].** Dashboard GRAAL arm added a verdict banner, re-rendering chart, aria-live confirmations — more features than baseline — and still lost. Effort went into functionality and process compliance, not into the visual finish the owner judges.
6. **The atlas is a link list, not food [Observed].** ~66 links with brief notes. Nothing distilled, nothing extracted, no values, patterns, or screenshots pulled into GRAAL. An agent mid-task will not browse 66 links; and even if it did, links are ingredients in a shop, not a meal.
7. **No assets [Observed].** No font library guidance with actual pairings, no icon system, no imagery/illustration direction with examples. Pilot outputs used system fonts and CSS/SVG only — finish capped before design began.
8. **No taste calibration [Observed].** No good-vs-weak pairs, no preference data, no record of what the owner (or any reviewer) actually rewards. GRAAL optimised for its own rules, not for judged quality.
9. **Scorecard without measurement [Inferred].** A quality scorecard exists as text/CLI printout, but nothing computes a score from a real rendered interface. Self-assessment by the same agent that built the thing is not evaluation.

## 5. What makes GRAAL go backwards — mechanisms, ranked

"Goes backwards" means: adding GRAAL made the output *worse* than the same agent alone (dashboard, marketing) or kept it weak in absolute terms. Ranked mechanisms:

**Mechanism 1 — Blindfolded building (no see-and-fix loop). [Observed]**
Senior finish comes from iteration against visible output. GRAAL runs built once, reasoned about code, and shipped. Spacing that looks fine in CSS can look broken on screen; hierarchy that reads well in a plan can collapse visually. Without eyes, GRAAL cannot catch its own ugliness — and neither could baseline, which is why both arms were weak. GRAAL's promised advantage was never exercised.

**Mechanism 2 — Text rules crowd out visual judgement. [Inferred]**
The agent's attention is finite. GRAAL loads it with process steps, anti-pattern lists, and compliance checks. Attention spent proving rule-following is attention not spent on composition, proportion, and polish. The run logs read like audit reports; the screens read like audit outcomes.

**Mechanism 3 — Anti-generic overcorrection. [Observed/Inferred]**
GRAAL pushes away from conventional patterns everywhere. But convention is often *earned*: clean SaaS dashboards are clean because ops managers scan them fast. GRAAL's paper/amber/dense ops-console traded familiarity and perceived polish for distinctiveness the dashboard context didn't reward. Distinctiveness is a marketing virtue and a dashboard risk; GRAAL applied it uniformly.

**Mechanism 4 — Added layers, added noise. [Observed]**
The verdict banner repeated alert information before the KPIs. GRAAL's discovery step ("name the worst problem first") produced an extra layer that cost mobile space and attention. Process steps generate artefacts; artefacts are not automatically value.

**Mechanism 5 — No concrete values, so defaults win. [Inferred]**
Told "use hierarchy, intentional density, coherent materials" without numbers, the agent falls back to its own average defaults — the same defaults baseline uses — plus GRAAL's surface styling. Result: baseline-quality layout with a GRAAL-flavoured skin. The marketing pair proves it: baseline independently chose warm paper, staff lines, serif, pendulum. GRAAL's direction was not unique value; it was the model's own instinct, formalised.

**Mechanism 6 — Ceiling effect on a strong baseline. [Observed]**
The baseline model is already good at these surfaces. GRAAL must add *judgement above* that ceiling. Process overhead that merely matches baseline instincts adds cost without lift — and any misstep (banner noise, off-context styling) drops below baseline.

**Mechanism 7 — Self-critique without external reference. [Observed]**
GRAAL critique compared output against GRAAL rules, not against top-class exemplars or user judgement. An output can pass every rule and still be weak — which is exactly what the owner saw.

**Mechanism 8 — One-shot budget shape. [Observed]**
Single-file, one pass, system fonts, no imagery. Even a senior designer constrained this way produces weaker work. GRAAL did not fight the constraint (e.g., by demanding iteration rounds or asset steps); it complied inside it.

## 6. What was missed

Everything visual, concrete, and comparative:

- **Exemplar libraries per surface** (dashboard, checkout, marketing, mobile app, forms, tables, empty states…) with annotation of *why* each works: hierarchy, type, spacing, density, colour, motion.
- **Concrete craft values:** type scales with real sizes/line-heights per context, spacing rhythms, density recipes (compact/comfortable/spacious with numbers), radius/elevation systems, colour palette construction method with worked examples, grid/layout recipes.
- **Component craft:** production-grade component specs and states (buttons, inputs, tables, cards, nav, modals, toasts…) distilled from mature systems, including micro-interactions and error/empty/loading excellence.
- **Pattern library with trade-offs:** when to use which pattern, what it costs, what breaks — not just pattern names.
- **Taste calibration data:** good-vs-weak pairs, owner preference votes, reviewer panels, anti-pattern gallery with before/after fixes.
- **Context judgement rules:** how excellence differs by surface (dashboard familiarity, checkout trust, marketing distinctiveness, consumer delight vs enterprise density), by audience, by device, by market.
- **Assets system:** font pairings with licensing, icon libraries, imagery/illustration direction, texture/material recipes.
- **Motion craft:** durations, easings, choreography examples — beyond "respect reduced motion."
- **Data-visualisation craft:** chart type selection, labelling, colour scales, dashboard composition exemplars.
- **Content/microcopy exemplars:** real before/after copy, error message library, money-honesty patterns (GRAAL's checkout strength, systematised).
- **Research evidence:** usability findings, conversion evidence, accessibility research — cited, dated, with limits — instead of generic advice.
- **Working visual QA tooling:** screenshot capture, viewport sweeps, contrast measurement, axe-style checks, diff/critique protocol with evidence attached.
- **Evaluation system:** rubric scoring by independent reviewers, regression benchmarks per release, absolute quality bar with reference screens.
- **Distillation pipeline:** a method to turn external sources into GRAAL-native knowledge (values, recipes, exemplars, anti-patterns) legally — link-based references, no copyrighted copying.

## 7. What would have been better

Counterfactuals — same effort, better aimed:

1. **Feed exemplars before rules.** Ten annotated top-class dashboards would have taught more than 16 brain topics combined. The agent could have matched composition, density, and polish against a visible bar.
2. **Make the agent look.** A mandatory screenshot → critique → fix → re-screenshot loop (minimum two rounds) would likely have lifted *both* absolute quality and GRAAL-vs-baseline difference, because baseline didn't iterate either.
3. **Give numbers, not adjectives.** "Dashboard KPI: 28–32px tabular, label 12px uppercase tracking-wide, card padding 16/20, gap 16" beats "intentional density" every time.
4. **Context-first art direction.** Dashboard: familiarity + scan speed + restrained accent. Marketing: distinctiveness + emotion. Checkout: trust + clarity. One GRAAL, three different excellences.
5. **Distill the atlas.** Instead of 66 links, extract from the best 15 sources: values, patterns, component specs, anti-patterns — into skills the agent actually loads.
6. **Calibrate taste with the owner early.** Twenty good-vs-weak pairs judged by the owner would have revealed his bar (polish/trust/familiarity weighting) before the pilot discovered it the hard way.
7. **Benchmark from day one.** If v0.1 had shipped with the pilot protocol and a published 1–2 result, GRAAL's roadmap would have been evidence-led from the start, and no "complete everything" perturbation could have promised what was never measured.
8. **Smaller, deeper skills.** Three deep skills (exemplar-driven art direction, component craft, visual QA loop) would beat ten shallow ones.

## 8. Evidence from pilot, per case

Method reminder **[Observed]**: same model, same frozen brief, isolated runs, sealed randomised X/Y, owner blind pairwise vote. Three cases, one repetition each (protocol target: two repetitions, 12 runs). One reviewer. No rubric scores, no screenshots, no axe runs in evidence packs. Small sample — directionally meaningful, not proof.

### Case 01 — Analytics dashboard (Northbeam Ops): Baseline won
- GRAAL added: verdict banner naming worst problem, warm paper/ink/amber ops-console direction, mono tabular numerals, semantic tokens, range selector re-rendering chart, aria-live alert confirmations. **[Observed]**
- Baseline: conventional clean SaaS, KPIs first, static sample values honestly logged, switchable state preview. **[Observed]**
- Owner: Y (baseline) wins; "not the absolute best version possible." Reason not yet given. **[Observed/Unknown]**
- Reading **[Inferred]**: GRAAL optimised distinctiveness + features; owner rewarded clean familiarity/polish. Extra banner layer possibly read as noise. Neither arm saw its own output.

### Case 02 — Checkout flow (Kaya Store): GRAAL won
- GRAAL: money-anxiety-first discovery, paper-receipt direction, "$0 today" vs PIN-approval timing honesty, confirm button restating amount+method, free cancellation, distinct empty-vs-invalid phone errors. **[Observed]**
- Baseline: also strong — sticky total bar, honest timing copy, full validation, review/confirmation. Product visual was an emoji on a gradient tile. **[Observed]**
- Owner: X (GRAAL) wins; "these interfaces are way too weak." **[Observed]**
- Reading **[Inferred]**: where the problem is trust and fear, GRAAL's discovery + microcopy judgement adds real value. But absolute finish still failed the owner's bar — relative win, absolute weakness.

### Case 03 — Marketing page (Tempo): Baseline won
- Both arms independently chose warm paper, staff-line motif, serif display, working metronome demo, honest pricing, no fake proof. **[Observed]**
- GRAAL: sheet-music notebook, rust/gold, alternating feature panels, computed contrast ratios. Baseline: practice-room identity, pendulum SVG, tap-tempo, dark how-it-works section. **[Observed]**
- Owner: X (baseline) wins. **[Observed]**
- Reading **[Inferred]**: GRAAL's anti-generic direction was not unique — the base model already produces product-specific marketing design. GRAAL added process, not lift. This is the most damaging result for GRAAL's current value claim, because marketing distinctiveness was supposed to be its home turf.

### Cross-case pattern **[Inferred]**
GRAAL helps when the core problem is *judgement about people* (fear, trust, money, recovery). GRAAL does not yet help when the core problem is *visual craft* (composition, polish, taste) — because it contains almost no visual craft knowledge and never looks at its output.

## 9. Architecture diagnosis

The skeleton is sound **[Observed]**: skills (procedures), brain (knowledge), workflows (sequences), templates (artefacts), atlas (external pointers), CLI (tooling), standards (scorecard, tokens, accessibility). Separation of concerns is clean; free/local-first; agent-agnostic adapters (AGENTS/CLAUDE/CODEX/GEMINI/Cursor/Copilot).

Architectural gaps **[Observed/Inferred]**:
- **No exemplar layer.** There is nowhere in the architecture for reference screens, annotated examples, or comparison pairs to live. Taste has no home.
- **No asset layer.** Fonts, icons, imagery, materials — no home, no guidance system.
- **No feedback layer.** Learning log exists (62 words) but no pipeline from judged outcomes (pilot votes, reviewer scores) back into skills/brain.
- **Knowledge is prose-only.** No structured data: no token value libraries beyond one neutral example, no component spec format with real content, no pattern database.
- **Atlas is a dead end.** Links point outward; nothing flows inward. Architecture collects, never digests.
- **CLI doesn't touch quality.** It scaffolds, validates structure, and prints a scorecard. It cannot render, screenshot, measure contrast, or score a real interface.

## 10. Content / brain diagnosis

Measured **[Observed]**: 16 brain topics, ~140–450 words each, ~4,300 words total. Sampled depth: typography gives roles and rules, zero scales/pairings/sizes; quality-and-taste gives a critique taxonomy, zero examples; motion 143 words; accessibility 176 words.

Diagnosis **[Inferred]**: the brain is a *table of contents of design knowledge*, not the knowledge itself. It names the right topics — hierarchy, typography, colour, interaction, responsive, data-heavy, microcopy, accessibility, motion, taste, patterns, art direction, anti-patterns, dataviz, research — which shows good instinct. But each topic is a summary a competent model already knows. Feeding an agent its own knowledge back as checklists cannot lift it above baseline. The brain must contain what the model does *not* reliably know: specific values, worked examples, trade-off decisions, failure cases, and visual references.

Also missing entirely **[Observed]**: pricing/monetisation design, onboarding, notifications, search/filter craft, forms depth, tables depth, dashboards depth, mobile-native patterns, design for low-end devices/low bandwidth, localisation depth, brand identity systems, illustration, photography direction, design ethics/dark patterns catalogue with examples, conversion evidence.

## 11. Skills diagnosis

Measured **[Observed]**: 10 skills, ~270–810 words each (graal-core largest). They describe workflow steps, inputs, outputs, and rules.

Diagnosis **[Inferred]**:
- Skills are *procedures without payload*. Art-direction skill tells the agent to choose a direction but supplies no exemplar directions to choose among, no palette/type recipes, no composition templates.
- Skills overlap and repeat generic advice; loading several skills multiplies process text without multiplying knowledge.
- No skill contains worked examples (input → excellent output) — the single most effective way to steer model behaviour.
- Visual-qa skill (399 words) describes inspection the agent cannot perform without tooling; in the pilot it degraded into CSS reasoning while keeping the name "critique/test" — a honesty risk GRAAL's own culture should flag.
- Missing skills for the owner's vision: exemplar research, component craft, asset direction, taste calibration, benchmark/evaluation operation.

## 12. Workflow diagnosis

Workflows **[Observed]**: end-to-end, Figma-to-code, MCP/connectors, research-and-references, skill composition, tool stacks, visual QA loop (118 words, 10 steps).

Diagnosis **[Inferred]**: workflows describe the *shape* of senior process (discover → art direct → systemize → build → critique → test) without the *substance* at each step or enforcement gates. Nothing forces iteration count, screenshot evidence, exemplar consultation, or rubric scoring before "done." A workflow that can be completed blindfolded in one pass will be. The pilot GRAAL runs followed the workflow faithfully — and still lost. Faithful execution of a shallow workflow produces shallow results reliably.

## 13. Tooling / CLI diagnosis

Measured **[Observed]**: Python CLI, 431 lines, commands init/install-skills/doctor/validate-tokens/validate-skills/audit/scorecard. Tests pass; no network calls; one `shutil.rmtree` in install --force to treat carefully.

Diagnosis **[Inferred]**: tooling validates *structure* (frontmatter, token shape, file presence) — useful, safe, honest. It measures nothing about *design quality*: no rendering, no screenshot, no contrast measurement, no layout/geometry checks, no accessibility automation, no benchmark runner. The scorecard prints criteria; it does not score. For a toolkit whose promise is finish quality, the tooling layer is aimed at the wrong target. The highest-value tool GRAAL could ship is the see-and-fix loop harness: render at viewports, capture, present for critique, record defects, iterate, attach evidence.

## 14. Visual QA diagnosis

This is the single biggest functional gap **[Observed]**:
- Doc: 118 words. Skill: 399 words. Tooling: none. Pilot execution: zero screenshots in six runs.
- Critique happened against rules and code, never against pixels or exemplars.
- Contrast was estimated from palette values (marketing GRAAL arm computed ratios — the honourable exception).
- Responsive behaviour was "reasoned from breakpoints," never seen at 390px or 1280px.

Senior designers iterate visually dozens of times per screen. GRAAL's loop, as executed, iterated zero times visually. Until render→see→critique→fix is real, enforced, and evidenced, GRAAL cannot credibly promise finish quality — full stop.

## 15. Taste / art-direction diagnosis

**[Observed]** All three GRAAL outputs: warm paper background, ink text, amber/rust accent, mono numerals, serif or humanist sans, anti-gradient/anti-glass/anti-pill stance. Baseline marketing and checkout also chose warm paper/amber. The "GRAAL look" is currently one look — and partly the base model's own default taste, formalised.

Diagnosis **[Inferred]**:
- GRAAL has *a* taste, not *taste range*. No palette of directions (clinical, playful, luxurious, brutalist, editorial, enterprise-dense, consumer-delight…) with recipes and exemplars for each.
- Anti-pattern lists (no gradients, no glass, no blobs, no pill-everything) define what to avoid, never what excellence looks like. Avoidance produces safe, muted, similar output.
- No calibration against judged preference: GRAAL doesn't know whether its taste wins with owners, clients, or users — pilot says: sometimes, not reliably.
- Art direction without assets (fonts, imagery, texture) collapses into colour+radius choices. Finish lives in typography, imagery, spacing rhythm, and detail — all underfed.

## 16. Context-judgement diagnosis

**[Observed]** Same recipe across dashboard/checkout/marketing. **[Inferred]** GRAAL lacks a context model: surface type × audience × device × market × business goal → which excellence matters most (familiarity vs distinctiveness vs trust vs speed vs delight), what density, what risk. Checkout won because trust happened to match GRAAL's strengths; dashboard lost because familiarity mattered more than distinctiveness and GRAAL didn't know. A senior designer's first judgement is "what kind of problem is this?" GRAAL's first move is currently "apply GRAAL."

Also missing context dimensions relevant to the owner **[Inferred]**: low-end Android, sunlight readability, low bandwidth, cash/mobile-money trust, French/Kirundi copy length, first-time smartphone users. (Note: GRAAL must not be applied to FIDALA until the owner lifts that boundary — but universal context judgement, including emerging-market contexts, is legitimate GRAAL feeding.)

## 17. Assets diagnosis

**[Observed]** Pilot outputs: system fonts, CSS shapes, inline SVG, one emoji product visual. GRAAL contains no font pairing library, no icon system guidance with sets, no imagery/illustration direction, no texture/material recipes, no asset licensing guidance beyond atlas links.

Diagnosis **[Inferred]**: finish is disproportionately assets. Top-class screens use considered typefaces, coherent iconography, real imagery or crafted illustration. An agent with system fonts and CSS blobs has a finish ceiling no rulebook can break. GRAAL needs an asset layer: curated free font pairings per direction, icon sets, illustration styles, photo direction, and rules for when assets are mandatory vs optional.

## 18. Evaluation diagnosis

Strengths **[Observed]**: benchmark protocol, blinded pairs, frozen briefs, honesty gates, published negative results. This is genuinely excellent and ahead of most tools.

Gaps **[Observed/Inferred]**:
- One repetition per case so far; protocol wants two. One reviewer (owner); taste vs deliverability not separated.
- No rubric scores recorded yet; pairwise preference only.
- No absolute quality bar: no reference screens defining "top-class" per surface, so "way too weak" can't yet be measured, only felt.
- No regression suite: future GRAAL versions have no fixed test set to prove improvement release over release (pilot briefs can become it).
- No independent/blind AI or human reviewer panel.
- Evidence packs incomplete: no screenshots, no axe, owner reasons mostly unrecorded.

## 19. Process / governance diagnosis

History **[Observed]**: ChatGPT built v0.1, then received a "complete everything" command, stalled/crashed repeatedly, claimed a local v0.2 that was never published and whose archive is lost/unverified; owner panicked that the project was ruined. Recovery: freeze/tag v0.1.0, operating-model docs, branch+PR discipline, Muse as steward, ChatGPT aside, staged milestones, benchmark gates. PRs #1–#4 merged and verified.

Diagnosis **[Inferred]**:
- The perturbation root cause was process, not malice: one giant command, no checkpoints, no visible todo/progress, unproven publishing route, claims ahead of evidence.
- The cure worked: small verifiable stages, diffs shown, owner merges, "done" = tested + in repo + commit hash.
- Remaining process risks: feeding mission scope explosion ("everything on earth") repeating the complete-everything pattern at research scale; collection without distillation milestones; claims ("greatest ever") running ahead of pilot evidence; single-steward dependency.
- Governance must now protect the feeding mission the same way: staged, prioritised, distilled into usable form, re-piloted per stage.

## 20. Myths / false assumptions

1. **"Collect everything and quality follows."** False. Collection ≠ distillation ≠ judgement. A library is not a designer. **[Observed via pilot]**
2. **"More rules = better design."** False past a point; rules crowd attention and produce compliance aesthetics. **[Inferred]**
3. **"Anti-generic = good."** False. Distinctiveness without polish/familiarity balance loses, especially on utilitarian surfaces. **[Observed: dashboard]**
4. **"The agent following process = senior process."** False. Senior process includes seeing, comparing, and iterating — the steps GRAAL skipped in execution.
5. **"Baseline is weak, so GRAAL easily wins."** False. Modern baseline models already produce product-specific, accessible, honest design. GRAAL must beat a strong opponent. **[Observed: marketing]**
6. **"Features added = value added."** False. Verdict banner, extra confirmations — features can be noise. Preference is the metric. **[Observed]**
7. **"Text knowledge transfers taste."** Mostly false. Taste is visual and comparative; it transfers via exemplars and judged pairs.
8. **"One great recipe fits all surfaces."** False. Context decides excellence. **[Observed across cases]**
9. **"v0.2 was nearly done."** Unverified and archive lost; treat as never existed. Claims without artefacts are not progress. **[Observed]**
10. **"Finish is a styling layer added at the end."** False. Finish is typography, spacing rhythm, assets, states, and iteration from the start.

## 21. Risks if unchanged

- **Credibility risk:** publishing "design intelligence" that loses blind tests invites deserved dismissal; honesty culture is the shield only if claims stay gated.
- **Opportunity risk:** owner time poured into collection that doesn't move judged quality; FIDALA starved meanwhile.
- **Template risk:** GRAAL output converges on one warm-paper look; users recognise "AI with GRAAL" the way they recognise generic AI.
- **Perturbation repeat:** giant feeding command → stall/crash/lost work, exactly as v0.2.
- **Legal risk:** scraping/copying exemplar screens, fonts, or proprietary system content without licence care.
- **Dependency risk:** paid reference tools (e.g., Mobbin search, Figma seats) quietly becoming required, breaking free/local promise.
- **Morale risk:** owner concludes his vision was wrong, when actually only the feeding method was wrong.

## 22. What senior designers actually do differently

**[Inferred from craft knowledge; to be verified/enriched in Data Collect]**
1. They have **seen** thousands of screens and can recall what top-class looks like per surface — instant visual bar.
2. They start from **context and constraints**, not style: user, task, device, business, risk.
3. They work in **concrete systems**: type scale, spacing rhythm, density, colour roles — numbers first, decoration last.
4. They **iterate visually**: sketch → render → squint → compare to references → fix → repeat, many rounds.
5. They sweat **states and edges**: empty, loading, error, overflow, long words, no data, too much data.
6. They choose **assets deliberately**: typeface pairing, icon coherence, imagery direction.
7. They know **pattern trade-offs** from evidence and experience, including when convention beats novelty.
8. They **critique against exemplars and user outcomes**, not against their own rules.
9. They manage **hierarchy ruthlessly**: one primary thing per screen, everything else subordinate.
10. They finish with **detail passes**: alignment, optical spacing, truncation, focus order, motion timing.

GRAAL currently encodes fragments of 2, 5, and 7 as text. It barely touches 1, 3, 4, 6, 8, 9, 10 in usable form. That gap *is* the diagnosis.

## 23. The feeding principle

Four distinct operations, in order of value:

1. **Collection** — finding sources. Necessary, lowest value alone. GRAAL over-invested here (atlas).
2. **Distillation** — extracting values, recipes, patterns, trade-offs, anti-patterns into GRAAL-native form agents actually load. GRAAL barely did this.
3. **Exemplars** — curated, annotated, judged examples of excellence and weakness per surface. GRAAL has none. This is how taste transfers.
4. **Loop** — render, see, critique against exemplars/rubric, fix, re-render, with evidence. GRAAL describes it, doesn't do it.

Feeding principle: **never collect what you won't distill; never distill what you won't exemplify; never ship what the loop hasn't seen.** Every source in the coming Data Collect mission must answer: what value/recipe/exemplar/anti-pattern does GRAAL extract, where does it live, and which pilot metric should move because of it?

## 24. What "fully fed" must mean, measurably

"Fully fed" cannot mean "collected everything on earth" — unmeasurable and endless. Proposed measurable definition **[Inferred — owner to approve]**:

- **Exemplar coverage:** for each core surface (dashboard, checkout/forms, marketing, mobile app, tables/data, onboarding, empty/error states), a pack of annotated top-class references + weak counter-examples, link-based and licence-safe.
- **Craft systems:** concrete value libraries (type scales, spacing/density recipes, colour construction, radius/elevation, motion timings) per context, inside skills.
- **Component craft:** spec/state coverage for the core component set, distilled from mature systems.
- **Asset layer:** font pairings, icon sets, imagery/illustration direction per art-direction family, all free/licence-clear.
- **Loop enforced:** every GRAAL run renders, screenshots at 390/1280, critiques vs exemplar+rubric, iterates ≥2 rounds, attaches evidence. No screenshot = not done.
- **Taste calibration:** judged pair dataset (owner + reviewers) growing per release; GRAAL directions tested against it.
- **Benchmark gate:** re-pilot on frozen briefs beats baseline in ≥2 of 3 cases across repetitions AND passes owner absolute bar ("would deliver to a client") — before any improvement claim.
- **Regression suite:** fixed briefs + rubric scores tracked per GRAAL version; no release regresses silently.

## 25. Prioritised fix order

1. **See-and-fix loop tooling + enforcement** (biggest single lever; lifts absolute quality immediately).
2. **Exemplar packs for the 3 pilot surfaces** (dashboard, checkout, marketing) — annotated, judged, licence-safe.
3. **Concrete craft values** distilled into skills (type, spacing/density, colour, component states).
4. **Context-judgement model** (surface × audience × risk → excellence recipe).
5. **Asset layer** (font pairings, icons, imagery direction per direction family).
6. **Taste calibration dataset** (owner-judged pairs; anti-pattern before/afters).
7. **Evaluation completion** (second repetitions, rubric scores, independent reviewer, absolute bar references).
8. **Distillation pipeline + atlas v2** (sources ranked by extraction value, licence/access noted).
9. **Re-pilot and publish**, whatever the result.

Note: Data Collect (A–Z source research) feeds items 2–6 and 8; it should be scoped by this diagnosis, not by "everything possible."

## 26. What NOT to do

- Do not issue another "complete everything" command — to any AI, including Muse.
- Do not collect sources without a distillation target and pilot metric.
- Do not copy copyrighted screens, fonts, or proprietary content into GRAAL; reference and annotate, licence-check everything.
- Do not make paid tools required; optional adapters only.
- Do not claim improvement before re-pilot evidence; do not publish v0.2 as better on faith.
- Do not apply GRAAL to FIDALA or existing projects until the owner explicitly lifts that boundary.
- Do not tune GRAAL on pilot briefs between repetitions (that corrupts the benchmark).
- Do not add more shallow skills/topics; deepen or delete.
- Do not let the atlas grow faster than distillation; a longer link list is not progress.

## 27. Open questions for owner

1. Your reasons, in your words: why did baseline dashboard and marketing beat GRAAL? What exactly looked weak? (Your taste data is gold.)
2. Absolute bar: which real products/screens represent "top-class" to you per surface? Name your exemplars.
3. Scope: is GRAAL for web, mobile, or both equally? Which surfaces first?
4. Reviewers: only you, or add independent judges for taste vs deliverability?
5. Budget shape: how much owner time per week for judging pairs/exemplars?
6. Licence stance: link-only references, or also self-made recreations of patterns?
7. Success definition: approve/amend the measurable "fully fed" definition in §24?
8. Data Collect scope: A–Z universal catalogue first, or pilot-surface-first deep dive? (Recommendation in bridge below.)

## 28. Appendix — evidence index

- `~/workspace/graal/PILOT_REPORT_V1.md` — pilot results, verdict, gates (also in repo `benchmarks/`, PR #4 merged `6c3017e`).
- `~/workspace/graal/WHY_GRAAL_UNDERFED.md` — first underfed diagnosis.
- `~/workspace/graal/pilot-runs/case01-pair1/` — dashboard RESULT.md, ANALYSIS.md, arm-A/arm-B RUN_LOG.md + index.html, blind X/Y, SEALED_KEY.json.
- `~/workspace/graal/pilot-runs/case02-pair1/` — checkout RESULT.md, run logs, blind pair.
- `~/workspace/graal/pilot-runs/case03-pair1/` — marketing RESULT.md, run logs, blind pair.
- `~/workspace/graal/review-v0.1.0/GRAAL/` — GRAAL v0.1.0 source sampled for this report: `docs/brain/` (16 topics, ~4,300 words), `skills/` (10 skills), `docs/workflows/VISUAL_QA_LOOP.md` (118 words), `docs/resources/RESOURCE_ATLAS.md` (1,934 words, ~66 links), `tools/graal.py` (431 lines), `templates/tokens/tokens.example.json`.
- Repo: `sameerkapour1/graal-design-intelligence`, v0.1.0 tag at `982bb82`, main 97 files after PR #4.
- Unknowns preserved: owner per-case reasons, second repetitions, rubric scores, screenshot/axe evidence, independent reviewer judgement.

---

## Bridge to the Data Collect mission

Diagnosis complete. The disease is not lack of links; it is lack of exemplars, concrete craft, assets, context judgement, taste calibration, and a working see-and-fix loop — fed as text rules instead of visual knowledge.

The next mission, **Data Collect**, should therefore research universally — A to Z, hidden and public: rules, bibles, guidelines, repos, research, exemplar libraries, design systems, component craft, typography, colour, motion, assets, evaluation, and more — but every candidate source must be captured with: what GRAAL extracts from it, licence/access, distillation target, priority, and which pilot metric it should move. Collection in service of distillation, exemplars, and the loop — never collection for its own sake.

Recommendation: run Data Collect in staged waves (pilot surfaces and loop first), verify sources instead of trusting lists, and re-pilot after each feeding stage. That is how GRAAL goes from rulebook to trained eye — and how the owner's vision gets its fair test.
