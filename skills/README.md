# GRAAL skill catalogue

All skills use the Agent Skills `SKILL.md` format and are original GRAAL instructions. Install individual skills with:

```bash
python3 tools/graal.py install-skills /path/to/project --skills graal-core,art-direction,design-system --agent agents
```

Or install the complete GRAAL set:

```bash
python3 tools/graal.py install-skills /path/to/project --skills all --agent agents
```

| Skill | Use when |
|---|---|
| `graal-core` | Substantial end-to-end product UI/UX work; orchestrates the process. |
| `product-discovery` | The problem, audience, requirements, or journey are unclear. |
| `design-research` | You need real-world pattern and product reference research. |
| `art-direction` | You need a distinctive, coherent, product-appropriate visual language. |
| `design-system` | Creating, extending, documenting, or auditing tokens/components. |
| `ui-implementation` | Turning an approved brief/design/system into working UI. |
| `ux-review` | Critiquing an existing experience and prioritizing usability issues. |
| `visual-qa` | Reviewing actual browser rendering and responsive states. |
| `accessibility` | Designing or reviewing inclusive semantics, keyboard, focus, contrast, and motion. |
| `motion` | Designing purposeful motion and interaction transitions. |

The core skill references the knowledge base in `docs/brain/`. Do not load all specialist skills on every task. For recommended combinations see `docs/workflows/SKILL_COMPOSITION.md`.
