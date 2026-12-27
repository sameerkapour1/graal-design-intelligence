---
name: design-research
description: Find, compare, and interpret real-world UI patterns and design references for a specific product problem; produce a source-backed pattern brief without copying another product's interface.
license: MIT
metadata:
  author: GRAAL
  version: 0.1.0
---

# Design Research

## Objective

Replace vague inspiration with evidence about how products solve similar tasks.

## Procedure

1. State the research question (e.g. “How do dense analytics products expose filters and saved views?”).
2. Identify relevant product category, user expertise, platform, task complexity, and risk.
3. Use available public sources first: official product documentation, open design systems, public product flows, standards, and credible design research. Use paid reference libraries only when the user has access; they are optional.
4. Capture 3–7 highly relevant references rather than collecting a large moodboard without a question.
5. For each reference, record: source/link, date observed, platform, task, pattern, what works, context/limitations, and what is transferable.
6. Separate visual evidence from inference. Screenshots can show appearance but not hidden component rules, interaction logic, or conversion performance.
7. Extract reusable principles: hierarchy, disclosure, navigation, feedback, error prevention, density, content model, interaction, responsive behavior.
8. Record anti-patterns and risks. Do not copy proprietary brand details, distinctive artwork, wording, or full layouts.
9. Translate research into requirements for the current product, not a direction to clone the reference.

## Research output

Create a compact `references.md` or section in `DESIGN.md` with:
- research question;
- source list and observation date;
- comparison matrix;
- transferable patterns;
- context mismatches;
- original design implications;
- unresolved questions.

## Quality bar

Every reference must answer a concrete question. A screenshot without source, date, purpose, and interpretation is weak evidence. Never state that a pattern is “best practice” solely because a famous product uses it.
