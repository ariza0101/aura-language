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
                "not_implemented_yet", "agent_instructions", "language_reference", "integrations_registry",
                "ai_agent_setup", "agent_skill_directories", "agent_skills")
    for key in required:
        if key not in manifest:
            errors.append(f"aura.json is missing required field: {key}")

    for key in ("agent_instructions", "language_reference", "ai_agent_setup"):
        target = manifest.get(key)
        if isinstance(target, str) and not (ROOT / target).is_file():
            errors.append(f"aura.json points to missing {key}: {target}")

    vscode_extension = manifest.get("vscode_extension")
    if vscode_extension and not (ROOT / vscode_extension / "package.json").is_file():
        errors.append(f"Missing VS Code extension package: {vscode_extension}")

    registry_target = manifest.get("integrations_registry")
    if isinstance(registry_target, str) and not (ROOT / registry_target).is_file():
        errors.append(f"Missing integrations registry: {registry_target}")
    elif isinstance(registry_target, str):
        try:
            registry = json.loads((ROOT / registry_target).read_text(encoding="utf-8"))
            if registry.get("schema_version") != 1 or not isinstance(registry.get("apps"), list):
                errors.append("Invalid Aura integrations registry schema")
            ids = [item.get("id") for item in registry.get("apps", []) if isinstance(item, dict)]
            if len(ids) != len(set(ids)):
                errors.append("Aura integrations registry contains duplicate IDs")
        except (OSError, json.JSONDecodeError) as exc:
            errors.append(f"Cannot read integrations registry: {exc}")

    for target in manifest.get("examples", []):
        if not (ROOT / target).is_file():
            errors.append(f"Missing Aura example: {target}")

    for provider, directory in manifest.get("agent_skill_directories", {}).items():
        for skill in manifest.get("agent_skills", []):
            skill_path = ROOT / directory / skill / "SKILL.md"
            if not skill_path.is_file():
                errors.append(f"Missing {provider} agent skill {skill}: {skill_path.relative_to(ROOT)}")

    instruction_files = manifest.get("agent_instruction_files", [])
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
