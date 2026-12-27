# Contributing to GRAAL

Thank you for helping improve open design intelligence for AI agents.

## Good contributions

- Evidence-based design guidance and corrections.
- Small, composable Agent Skills with clear inputs and outputs.
- Reproducible workflows and framework adapters.
- Tests for CLI behavior, token validation, and skill metadata.
- Accessibility, localization, and responsive-design improvements.
- Resource-atlas updates with primary links, license notes, and verification dates.

## Contribution process

1. Open an issue describing the problem or proposed change.
2. Keep changes focused; avoid bundling unrelated style opinions.
3. Cite authoritative standards or primary documentation where relevant.
4. Distinguish normative requirements, recommendations, and personal heuristics.
5. Add or update tests for code changes.
6. Submit a pull request with rationale, trade-offs, and verification steps.

## Design guidance quality bar

Prefer specific, testable guidance over vague adjectives. Explain context and trade-offs. Do not treat a single aesthetic as universally correct. Avoid copying third-party skills or documentation; link to upstream projects and respect their licenses.

## Local checks

```bash
python3 tools/graal.py validate-skills
python3 -m unittest discover -s tests -v
```
