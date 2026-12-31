"""Validate Aura's repository metadata and documented local links."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def readme_links(markdown: str) -> list[str]:
    """Return local and external Markdown link targets from a document."""
    return re.findall(r"\]\(([^)]+)\)", markdown)


def validate() -> list[str]:
    errors: list[str] = []
    manifest_path = ROOT / "aura.json"
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return [f"Cannot read aura.json: {exc}"]

    required = ("schema_version", "name", "version", "runtime", "implemented_features",
                "not_implemented_yet", "agent_instructions", "language_reference")
    for key in required:
        if key not in manifest:
            errors.append(f"aura.json is missing required field: {key}")

    for key in ("agent_instructions", "language_reference"):
        target = manifest.get(key)
        if isinstance(target, str) and not (ROOT / target).is_file():
            errors.append(f"aura.json points to missing {key}: {target}")

    for target in manifest.get("examples", []):
        if not (ROOT / target).is_file():
            errors.append(f"Missing Aura example: {target}")

    instruction_files = (
        "AGENTS.md", "CLAUDE.md", "GEMINI.md",
        ".github/copilot-instructions.md", ".cursor/rules/aura.mdc",
        ".aider.conf.yml", ".roo/rules/aura.md", ".clinerules/01-aura.md",
        ".windsurf/rules/aura.md", ".continue/rules/aura.md", "llms.txt",
    )
    for target in instruction_files:
        if not (ROOT / target).is_file():
            errors.append(f"Missing AI instruction file: {target}")

    readme = ROOT / "README.md"
    if readme.is_file():
        markdown = readme.read_text(encoding="utf-8")
        for raw_target in readme_links(markdown):
            target = raw_target.split("#", 1)[0].strip()
            if not target or "://" in target or target.startswith("mailto:"):
                continue
            if not (ROOT / target).exists():
                errors.append(f"README links to missing path: {target}")
    else:
        errors.append("README.md is missing")

    return errors


def main() -> int:
    errors = validate()
    if errors:
        for error in errors:
            print(f"FAIL: {error}", file=sys.stderr)
        return 1
    print("Aura repository metadata and README links: OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
