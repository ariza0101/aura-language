"""Discover and run Aura-native skill packs stored as .aura programs."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys
from typing import Any

_SKILL_DIR = Path(__file__).with_name("skillpacks")


def load_skill(skill_id: str) -> dict[str, Any]:
    """Execute a trusted built-in Aura skill module and return its data."""
    if not skill_id or any(ch not in "abcdefghijklmnopqrstuvwxyz0123456789-" for ch in skill_id):
        raise ValueError("Skill IDs may contain lowercase letters, numbers, and hyphens only")
    path = (_SKILL_DIR / f"{skill_id}.aura").resolve()
    if path.parent != _SKILL_DIR.resolve() or not path.is_file():
        raise ValueError(f"Unknown Aura skill '{skill_id}'")
    from . import Interpreter
    result = Interpreter().run_file(path)
    if not isinstance(result, dict):
        raise ValueError(f"Skill '{skill_id}' must return a map")
    required = {"id", "title", "summary", "workflow", "guardrails"}
    if not required <= result.keys() or result["id"] != skill_id:
        raise ValueError(f"Skill '{skill_id}' has an invalid result contract")
    for field in ("workflow", "guardrails"):
        if not isinstance(result[field], list) or not all(isinstance(x, str) and x for x in result[field]):
            raise ValueError(f"Skill '{skill_id}' field '{field}' must be an array of strings")
    return result


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="aura skill", description="Explore Aura-native AI skill packs.")
    sub = parser.add_subparsers(dest="command", required=True)
    listing = sub.add_parser("list", help="List built-in Aura skill packs")
    listing.add_argument("--json", action="store_true")
    show = sub.add_parser("show", help="Show a skill's Aura-authored workflow")
    show.add_argument("skill_id")
    show.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    try:
        files = sorted(_SKILL_DIR.glob("*.aura"))
        skills = [load_skill(path.stem) for path in files]
    except (OSError, ValueError, Exception) as exc:
        print(f"aura skill: {exc}", file=sys.stderr)
        return 1
    if args.command == "list":
        if args.json:
            print(json.dumps([{"id": x["id"], "title": x["title"], "summary": x["summary"]} for x in skills], indent=2))
        else:
            for item in skills:
                print(f'{item["id"]:<22} {item["title"]} — {item["summary"]}')
            print(f"\n{len(skills)} Aura-native skill packs.")
        return 0
    item = next((x for x in skills if x["id"] == args.skill_id), None)
    if item is None:
        print(f"Unknown skill '{args.skill_id}'. Run 'aura skill list'.", file=sys.stderr)
        return 2
    if args.json:
        print(json.dumps(item, indent=2))
        return 0
    print(f'{item["title"]} ({item["id"]})\n{item["summary"]}\n')
    print("Workflow:")
    for index, step in enumerate(item["workflow"], 1):
        print(f"  {index}. {step}")
    print("Guardrails:")
    for rule in item["guardrails"]:
        print(f"  - {rule}")
    print(f"Source: aura/skillpacks/{item['id']}.aura")
    return 0
