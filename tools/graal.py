#!/usr/bin/env python3
"""GRAAL local toolkit. Standard-library only; no network or telemetry."""
from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import sys
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any, Iterable

ROOT = Path(__file__).resolve().parents[1]
SKIP_DIRS = {
    ".git", ".next", ".nuxt", ".svelte-kit", ".turbo", ".venv", "venv",
    "node_modules", "dist", "build", "coverage", "vendor", "storybook-static",
    "__pycache__", ".idea", ".vscode",
}
SOURCE_SUFFIXES = {".css", ".scss", ".sass", ".less", ".html", ".vue", ".svelte", ".tsx", ".jsx"}


@dataclass
class Finding:
    severity: str
    code: str
    path: str
    message: str
    recommendation: str


def read_json(path: Path) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        raise ValueError(f"File not found: {path}")
    except json.JSONDecodeError as exc:
        raise ValueError(f"Invalid JSON at {path}:{exc.lineno}:{exc.colno}: {exc.msg}")


def flatten_tokens(data: Any) -> tuple[dict[str, dict[str, Any]], list[str]]:
    """Collect DTCG token paths and structural errors. A $value object is a token."""
    tokens: dict[str, dict[str, Any]] = {}
    errors: list[str] = []

    def visit(node: Any, path: tuple[str, ...] = (), inherited_type: str | None = None) -> None:
        if not isinstance(node, dict):
            return
        group_type = node.get("$type", inherited_type)
        is_token = "$value" in node
        children = [k for k in node if not k.startswith("$")]
        if is_token:
            if children:
                errors.append(f"{'.'.join(path) or '<root>'}: object contains both $value and child groups/tokens")
            if not path:
                errors.append("<root>: root object cannot be a design token")
            token_path = ".".join(path)
            tokens[token_path] = node
            if "$type" not in node and inherited_type is None:
                errors.append(f"{token_path}: token has no $type and does not inherit one from a group")
            if node.get("$value") is None:
                errors.append(f"{token_path}: $value must not be null")
        else:
            for key in children:
                value = node[key]
                if isinstance(value, dict):
                    visit(value, path + (key,), group_type)
                elif isinstance(value, list):
                    # Lists in groups are not valid token groups; list values belong inside a token's $value.
                    errors.append(f"{'.'.join(path + (key,))}: group child is a list; put composite data under a token $value")

    if not isinstance(data, dict):
        errors.append("<root>: token document must be a JSON object")
    else:
        visit(data)
    return tokens, errors


def validate_tokens(path: Path) -> tuple[list[str], list[str]]:
    data = read_json(path)
    tokens, errors = flatten_tokens(data)
    warnings: list[str] = []
    alias_re = re.compile(r"\{([^{}]+)\}")

    def scan_value(value: Any, token_path: str) -> None:
        if isinstance(value, str):
            for alias in alias_re.findall(value):
                if alias not in tokens:
                    errors.append(f"{token_path}: unresolved alias {{{alias}}}")
        elif isinstance(value, list):
            for item in value:
                scan_value(item, token_path)
        elif isinstance(value, dict):
            # DTCG composite values can contain aliases in nested objects.
            for item in value.values():
                scan_value(item, token_path)

    for token_path, token in tokens.items():
        scan_value(token.get("$value"), token_path)
        # Encourage descriptions for purpose-based tokens; primitive scale values
        # are often self-explanatory and otherwise create noisy warnings.
        if not token.get("$description") and any(part in {"semantic", "component"} for part in token_path.split(".")):
            warnings.append(f"{token_path}: consider adding $description for maintainers and agents")

    if not tokens:
        warnings.append("No tokens found. Confirm that the file uses DTCG-style objects with $value properties.")
    return errors, warnings


def iter_source_files(root: Path) -> Iterable[Path]:
    for current, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS and (not d.startswith(".") or d == ".github")]
        current_path = Path(current)
        for filename in files:
            path = current_path / filename
            if path.suffix.lower() in SOURCE_SUFFIXES and path.stat().st_size <= 1_500_000:
                yield path


def run_audit(root: Path) -> list[Finding]:
    findings: list[Finding] = []
    if not root.exists() or not root.is_dir():
        raise ValueError(f"Project directory does not exist: {root}")

    required_docs = {
        "PRODUCT.md": "Document the audience, user job, success signals, constraints, and key states.",
        "DESIGN.md": "Document the approved art direction, tokens, component rules, and anti-references.",
        "UX_GUIDELINES.md": "Document journeys, interaction contracts, content rules, and accessibility expectations.",
    }
    for filename, recommendation in required_docs.items():
        if not (root / filename).exists():
            findings.append(Finding("WARN", "MISSING_CONTEXT", filename,
                                    f"{filename} is missing; the agent may invent product or design context.", recommendation))

    token_candidates = [
        root / "design-tokens" / "tokens.json",
        root / "tokens" / "tokens.json",
        root / "tokens.json",
    ]
    existing_tokens = [p for p in token_candidates if p.exists()]
    if not existing_tokens:
        findings.append(Finding("INFO", "NO_TOKEN_FILE", "design-tokens/tokens.json",
                                "No conventional token file was found. The project may still have tokens elsewhere.",
                                "Identify the canonical token source (CSS variables, Figma variables, JSON, or another system) and document it in DESIGN.md."))
    else:
        for token_path in existing_tokens:
            try:
                errors, warnings = validate_tokens(token_path)
                for issue in errors:
                    findings.append(Finding("WARN", "TOKEN_INVALID", str(token_path.relative_to(root)), issue,
                                            "Fix the token structure or alias; run the production token toolchain for full validation."))
                for issue in warnings:
                    findings.append(Finding("INFO", "TOKEN_DOCUMENTATION", str(token_path.relative_to(root)), issue,
                                            "Add descriptions where they clarify semantic intent."))
            except ValueError as exc:
                findings.append(Finding("WARN", "TOKEN_PARSE", str(token_path.relative_to(root)), str(exc),
                                        "Repair JSON and validate the token file again."))

    patterns: list[tuple[str, re.Pattern[str], str, str]] = [
        ("DECORATIVE_GRADIENT", re.compile(r"(?:linear|radial|conic)-gradient\s*\(", re.I),
         "Gradient found. This is not inherently wrong, but check that it serves hierarchy, brand, or meaning rather than generic decoration.",
         "Review the gradient's purpose, contrast, and behavior across themes and content."),
        ("PILL_EVERYTHING", re.compile(r"border-radius\s*:\s*(?:9999px|50%)|rounded-full", re.I),
         "Pill/full-round treatment found. It may be correct for chips or circular controls, but should not become the default for unrelated containers.",
         "Check component semantics and the radius scale in DESIGN.md; use full rounding only where the shape has a reason."),
        ("GLASS_BLUR", re.compile(r"backdrop-filter\s*:\s*blur|backdrop-blur", re.I),
         "Backdrop blur found. It can reduce legibility or add unnecessary visual effects if used decoratively.",
         "Check contrast, performance, layering, fallback behavior, and whether blur communicates a real overlay."),
        ("RAW_HEX_COLOR", re.compile(r"(?:^|[;{\s])(?:color|background(?:-color)?|border(?:-color)?|outline-color)\s*:\s*#[0-9a-fA-F]{3,8}\b", re.I),
         "Raw hex color found in a component/style file. This may bypass semantic tokens.",
         "Check whether the value belongs in a canonical token file; prefer semantic token references in component styles."),
        ("SHADOW_USAGE", re.compile(r"box-shadow\s*:\s*(?!none)[^;]+", re.I),
         "Shadow found. Check that elevation expresses layering rather than being applied to every content block.",
         "Use a documented elevation token and verify contrast, performance, and dark-mode behavior."),
    ]

    for source in iter_source_files(root):
        try:
            content = source.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        rel = str(source.relative_to(root))
        for code, pattern, message, recommendation in patterns:
            matches = list(pattern.finditer(content))
            if matches:
                lines = sorted({content.count("\n", 0, m.start()) + 1 for m in matches})
                excerpt = ", ".join(str(n) for n in lines[:8])
                findings.append(Finding("INFO", code, rel,
                                        f"{message} Occurrences: {len(matches)} (line(s) {excerpt}).",
                                        recommendation))

    # Tooling visibility. Presence is informational; absence is not a failure for all projects.
    package_json = root / "package.json"
    if package_json.exists():
        try:
            package = read_json(package_json)
            scripts = package.get("scripts", {}) if isinstance(package, dict) else {}
            if not any(k in scripts for k in ("test", "test:e2e", "e2e", "storybook")):
                findings.append(Finding("INFO", "NO_VISIBLE_UI_TEST", "package.json",
                                        "No conventional test/e2e/Storybook script was found in package.json.",
                                        "Document the project's validation commands or add appropriate interaction/visual tests."))
        except ValueError:
            findings.append(Finding("WARN", "PACKAGE_JSON_INVALID", "package.json",
                                    "package.json could not be parsed.", "Fix package.json before relying on scripts."))

    if not findings:
        findings.append(Finding("INFO", "NO_HEURISTIC_FINDINGS", ".",
                                "No GRAAL static heuristics raised findings. This is not proof of design quality or accessibility.",
                                "Still inspect real browser behavior, user journeys, accessibility, content, and responsive states."))
    return findings


def init_project(target: Path, force: bool = False) -> list[Path]:
    target.mkdir(parents=True, exist_ok=True)
    files = {
        "AGENTS.md": ROOT / "templates" / "project" / "GRAAL_AGENTS.fragment.md",
        "PRODUCT.md": ROOT / "templates" / "project" / "PRODUCT.md",
        "DESIGN.md": ROOT / "templates" / "project" / "DESIGN.md",
        "UX_GUIDELINES.md": ROOT / "templates" / "project" / "UX_GUIDELINES.md",
        "COMPONENT_CONTRACT.template.md": ROOT / "templates" / "project" / "COMPONENT_CONTRACT.md",
        "design-tokens/tokens.json": ROOT / "templates" / "tokens" / "tokens.example.json",
    }
    created: list[Path] = []
    for relative, source in files.items():
        destination = target / relative
        if destination.exists() and not force:
            continue
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, destination)
        created.append(destination)
    return created


def command_doctor(root: Path) -> int:
    commands = ["python3", "node", "npm", "npx", "playwright", "playwright-cli", "git"]
    print(f"GRAAL environment check — {root.resolve()}")
    for command in commands:
        path = shutil.which(command)
        print(f"{'FOUND' if path else 'MISSING':7} {command}{' — ' + path if path else ''}")
    print("\nOptional checks (not required):")
    print(f"{'FOUND' if (root / 'package.json').exists() else 'NOT FOUND'} package.json")
    print(f"{'FOUND' if (root / 'playwright.config.ts').exists() or (root / 'playwright.config.js').exists() else 'NOT FOUND'} Playwright config")
    print(f"{'FOUND' if (root / 'storybook').exists() or (root / '.storybook').exists() else 'NOT FOUND'} Storybook configuration")
    print("\nGRAAL core has no Python package dependencies and makes no network calls.")
    return 0


def print_scorecard() -> None:
    print("GRAAL QUALITY SCORECARD — score relevant dimensions 0–4 and attach evidence")
    rows = [
        ("Product/task fit", "Can the intended user accomplish the job?"),
        ("Hierarchy", "Is the next action and most important information obvious?"),
        ("Visual direction", "Is the visual language intentional and product-specific?"),
        ("Typography", "Are hierarchy, legibility, line length, and numerals sound?"),
        ("Layout/density", "Are grouping, rhythm, alignment, and information density appropriate?"),
        ("Design-system integrity", "Are tokens, components, and variants consistent?"),
        ("Interaction", "Do actions, feedback, validation, and recovery work?"),
        ("Responsive", "Does layout adapt to supported sizes and input modes?"),
        ("Accessibility", "Are semantics, keyboard, focus, contrast, and motion reviewed?"),
        ("Content", "Is copy clear, specific, inclusive, and realistic?"),
        ("Performance", "Is the interface fast and stable under expected conditions?"),
        ("Validation", "Was the running UI tested with reproducible evidence?"),
    ]
    for name, question in rows:
        print(f"- [ ] {name}: {question}")
    print("\n0=broken, 1=weak, 2=adequate, 3=strong, 4=exceptional. Unknown evidence is not a 4.")
    print("A blocker in task fit, interaction, responsive behavior, or accessibility cannot be averaged away.")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="graal", description="GRAAL local design-intelligence and quality toolkit")
    sub = parser.add_subparsers(dest="command", required=True)

    init_parser = sub.add_parser("init", help="Create starter product/design context files")
    init_parser.add_argument("path", nargs="?", default=".", help="Target project directory")
    init_parser.add_argument("--force", action="store_true", help="Overwrite existing generated files")

    doctor_parser = sub.add_parser("doctor", help="Check local environment and optional UI tooling")
    doctor_parser.add_argument("path", nargs="?", default=".", help="Project directory")

    install_parser = sub.add_parser("install-skills", help="Install selected GRAAL skills into an agent skill directory")
    install_parser.add_argument("path", nargs="?", default=".", help="Target project directory")
    install_parser.add_argument("--skills", default="graal-core", help="Comma-separated skill names, or 'all'")
    install_parser.add_argument("--agent", choices=("agents", "claude", "cursor", "all"), default="agents",
                                help="Target skill directory convention")
    install_parser.add_argument("--force", action="store_true", help="Overwrite existing installed skills")

    token_parser = sub.add_parser("validate-tokens", help="Run basic DTCG token structure and alias checks")
    token_parser.add_argument("path", help="Path to token JSON file")

    skill_parser = sub.add_parser("validate-skills", help="Check GRAAL Agent Skill frontmatter and naming")
    skill_parser.add_argument("path", nargs="?", default=str(ROOT / "skills"), help="Skills directory")

    audit_parser = sub.add_parser("audit", help="Run explainable static heuristics against a project")
    audit_parser.add_argument("path", nargs="?", default=".", help="Project directory")
    audit_parser.add_argument("--json", action="store_true", help="Print machine-readable JSON")

    sub.add_parser("scorecard", help="Print the GRAAL quality scorecard")

    args = parser.parse_args(argv)
    try:
        if args.command == "init":
            created = init_project(Path(args.path).expanduser().resolve(), args.force)
            if created:
                print("Created:")
                for path in created:
                    print(f"  + {path}")
            else:
                print("No files created (all starter files already exist). Use --force to overwrite.")
            print("Next: complete PRODUCT.md, DESIGN.md, UX_GUIDELINES.md and review AGENTS.md.")
            return 0

        if args.command == "doctor":
            return command_doctor(Path(args.path).expanduser().resolve())

        if args.command == "install-skills":
            target = Path(args.path).expanduser().resolve()
            requested = [item.strip() for item in args.skills.split(",") if item.strip()]
            available = sorted(p.name for p in (ROOT / "skills").iterdir() if p.is_dir() and (p / "SKILL.md").exists())
            if requested == ["all"]:
                selected = available
            else:
                selected = requested
                unknown = sorted(set(selected) - set(available))
                if unknown:
                    raise ValueError(f"Unknown skill(s): {', '.join(unknown)}. Available: {', '.join(available)}")
            destinations = []
            if args.agent in ("agents", "all"):
                destinations.append(target / ".agents" / "skills")
            if args.agent in ("claude", "all"):
                destinations.append(target / ".claude" / "skills")
            if args.agent in ("cursor", "all"):
                destinations.append(target / ".cursor" / "skills")
            installed = []
            for base in destinations:
                for skill_name in selected:
                    source = ROOT / "skills" / skill_name
                    destination = base / skill_name
                    if destination.exists() and not args.force:
                        print(f"SKIP existing: {destination} (use --force to overwrite)")
                        continue
                    if destination.exists():
                        shutil.rmtree(destination)
                    destination.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copytree(source, destination)
                    installed.append(destination)
            for destination in installed:
                print(f"INSTALLED {destination}")
            if not installed:
                print("No skills installed.")
            print("Reminder: load specialist skills only when relevant; avoid conflicting overlapping instructions.")
            return 0

        if args.command == "validate-tokens":
            token_path = Path(args.path).expanduser().resolve()
            errors, warnings = validate_tokens(token_path)
            if errors:
                print("ERRORS:")
                for error in errors:
                    print(f"  - {error}")
            if warnings:
                print("WARNINGS:")
                for warning in warnings:
                    print(f"  - {warning}")
            if not errors and not warnings:
                print("Token structure and local alias references look valid (basic GRAAL checks only).")
            return 1 if errors else 0

        if args.command == "validate-skills":
            skill_root = Path(args.path).expanduser().resolve()
            if not skill_root.exists() or not skill_root.is_dir():
                raise ValueError(f"Skills directory does not exist: {skill_root}")
            errors = []
            count = 0
            for skill_file in sorted(skill_root.glob("*/SKILL.md")):
                count += 1
                text = skill_file.read_text(encoding="utf-8")
                if not text.startswith("---\n"):
                    errors.append(f"{skill_file}: missing YAML frontmatter")
                    continue
                parts = text.split("---", 2)
                if len(parts) < 3:
                    errors.append(f"{skill_file}: malformed frontmatter")
                    continue
                front = parts[1]
                name_match = re.search(r"^name:\s*([a-z0-9-]+)\s*$", front, re.M)
                desc_match = re.search(r"^description:\s*(.+)$", front, re.M)
                expected = skill_file.parent.name
                if not name_match:
                    errors.append(f"{skill_file}: missing or invalid name field")
                elif name_match.group(1) != expected:
                    errors.append(f"{skill_file}: name '{name_match.group(1)}' does not match directory '{expected}'")
                if not desc_match or not desc_match.group(1).strip():
                    errors.append(f"{skill_file}: missing description field")
                if not parts[2].strip():
                    errors.append(f"{skill_file}: missing skill instructions")
            if errors:
                print("Skill validation errors:")
                for error in errors:
                    print(f"  - {error}")
                return 1
            print(f"Validated {count} skill(s): frontmatter, directory names, and instruction bodies are present.")
            return 0

        if args.command == "audit":
            root = Path(args.path).expanduser().resolve()
            findings = run_audit(root)
            if args.json:
                print(json.dumps({"root": str(root), "heuristic_only": True, "findings": [asdict(f) for f in findings]}, indent=2))
            else:
                print(f"GRAAL static audit — {root}\n")
                for finding in findings:
                    print(f"[{finding.severity}] {finding.code} — {finding.path}")
                    print(f"  {finding.message}")
                    print(f"  Recommendation: {finding.recommendation}\n")
                print("NOTE: Static heuristics are prompts for human/agent inspection, not automatic design judgments or accessibility certification.")
            return 0

        if args.command == "scorecard":
            print_scorecard()
            return 0

    except (OSError, ValueError) as exc:
        print(f"GRAAL error: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
