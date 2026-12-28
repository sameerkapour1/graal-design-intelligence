# GRAAL Stage 1 — Benchmark & Validation Protocol

Status: APPROVED by owner 2026-12-28. Steward: Muse. ChatGPT aside (reviewer only via owner).
Gate rule: no v0.2 publication, and no public claim that GRAAL improves output, until this protocol is approved and at least the pilot (Phase A) is run and reported — including failures.

## 1. Question
Does giving an AI coding agent GRAAL (skills + design brain + workflow + templates, v0.1.0 frozen at `982bb82`) produce measurably better interface outcomes than the same agent without GRAAL, on the same brief, model, and budget?

Null hypothesis: no difference. We are trying to *fail* to prove GRAAL helps; if it survives that, the claim is earned.

## 2. Design: paired, blinded, constrained-spec/open-solution
- **Arms:** A = baseline agent (brief only). B = GRAAL-assisted agent (brief + GRAAL installed, workflow followed).
- **Pairing:** same brief, same model/version, same environment, comparable time/token budget, fresh session/workspace per run. Order randomised; no arm sees the other's output.
- **Constrained spec, open solution:** fix product requirements, required screens, content/data, constraints; leave hierarchy, layout, components, visual presentation to the agent. (FigmaEval paradigm.)
- **Blinding:** reviewers see outputs labelled X/Y with randomised left/right placement, never arm identity. Full-view + scroll before voting. (UI-Bench protocol.)
- **Two judgement types:** (1) blind pairwise preference — "which would you deliver to a client?"; (2) rubric scoring on decoupled dimensions. Preference is primary; rubric explains *why*.

## 3. Cases (Phase A pilot)
Three briefs, fixed content packs, no real user data, no FIDALA (GRAAL is not used on existing projects yet):
1. **Analytics dashboard** — dense data, hierarchy, states (empty/loading/error), desktop+mobile.
2. **Checkout flow** — trust, forms, error handling, money honesty, mobile-first.
3. **Product marketing page** — art direction, distinctiveness vs generic template, typography.
Each brief states: user/job, required screens/elements, exact content/data, constraints (free fonts, no paid assets), accessibility baseline WCAG 2.2 AA targets, deliverable format (runnable HTML/CSS/JS or repo), viewports 390×844 and 1280×800.

## 4. Runs and sample honesty
- Phase A: 3 cases × 2 arms × **2 repetitions** = 12 runs. Repetitions expose run-to-run variance; a single run is an anecdote.
- Agent outputs vary run to run even at temperature 0; small samples cannot detect small effects. Phase A can only detect *large* effects and surface failure modes. **No statistical-significance or percentage-improvement claims from Phase A.** Report paired differences per case, win/loss/tie counts, and variance.
- Phase B (only if Phase A shows promise): expand cases (target ≥10 briefs) and repetitions before any public comparative claim; pre-register analysis.
- Record every run, including crashes/timeouts/refusals. Cherry-picking seeds/runs is prohibited; number of variants tried is reported.

## 5. Rubric (0–4 anchored per dimension, evidence required per score)
1. Task fit & completeness (brief requirements actually met)
2. Information hierarchy & layout
3. Visual distinctiveness / art direction (product-specific, not generic template)
4. Consistency & system coherence (tokens, components, states)
5. Usability & interaction (flows, feedback, error recovery)
6. Accessibility (contrast, focus, semantics, target size — checked, not claimed)
7. Responsive behaviour (both viewports, no overflow/breakage)
8. Deliverable quality (runnable, organised, honest limitations)
Anchors: 0 absent/broken · 1 weak · 2 acceptable · 3 strong · 4 exemplary. Every score cites screenshot/element/test evidence. Automated checks (contrast, axe-core if available, overflow, console errors) are reported separately from human judgement and never converted into a fake "taste score" or WCAG conformance claim.

## 6. Reviewers
- Minimum Phase A: owner + steward-scored rubric (steward scores blind where practical; steward did not run the arms it scores, or that conflict is declared) + blind pairwise by owner.
- Preferred: ≥1 independent human reviewer (designer/developer) blind to arms. ChatGPT may be used by owner as an additional blind reviewer only if given X/Y outputs without arm identity; its scores are labelled AI-reviewer, never ground truth.
- Report inter-reviewer agreement plainly (exact/adjacent agreement); disagreements are findings, not errors to hide.

## 7. Evidence pack per run (no pack = run doesn't count)
Brief version/hash · arm (sealed until scoring done) · model/version/date · environment · prompt(s) verbatim · GRAAL version/commit (arm B) · time + token/cost estimate · source commit/files · screenshots desktop+mobile (full page) · browser QA output (console, overflow, contrast/axe if run) · reviewer scores + pairwise votes · failure notes.
Stored in repo under `benchmarks/results/<date>-<case>-<run>/` via branch + PR; large binaries minimised (compressed screenshots).

## 8. Controls against self-deception
- Briefs and rubric frozen before runs; changes versioned and applied to both arms or the pair is rerun.
- Baseline gets the same content pack and constraints; GRAAL arm's only advantage is GRAAL itself (no extra human hints).
- No tuning GRAAL on the pilot briefs between repetitions (that is test-set tuning); improvements go into a later version and a fresh case set.
- Hold out at least one Phase B brief never shown during development.
- Publish failures and negative results in the report; a GRAAL loss is a valid, valuable outcome.

## 9. Decision gates
- **Proceed to v0.2 publication work** if: protocol approved AND v0.2 archive inspected (separate task) AND Phase A evidence packs complete (win or lose).
- **Claim "GRAAL helps"** only if Phase A shows consistent paired advantage (preference + rubric) across ≥2 of 3 cases with no accessibility/responsive regression — and even then wording is "pilot evidence", not proof.
- **Stop/redesign** if GRAAL arm loses or ties across cases, or wins only on decoration while losing usability/accessibility: fix the brain/skills before more engineering.

## 10. Cost & constraints
Free/local-first: runs use tools already available to owner/steward; no paid model/API/design-tool requirement. Owner time budget: brief approval + blind review session (target ≤60 min). Steward runs and packages evidence.

## 11. Deliverables of Stage 1
1. This protocol (approved version in repo `docs/project/` or `benchmarks/PROTOCOL.md` via PR).
2. Three frozen briefs + content packs.
3. Rubric + scoring sheet template.
4. Phase A run plan (dates, agents/models, order randomisation, sealing method).
Then Phase A execution is its own approved stage — not bundled into protocol approval.
