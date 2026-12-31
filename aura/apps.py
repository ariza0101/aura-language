"""Inspect Aura's app, plugin, and connector directory."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import sys
from typing import Any

_REGISTRY = Path(__file__).with_name("integrations.json")
_ID_PATTERN = re.compile(r"^[a-z0-9][a-z0-9._-]{2,79}$")
_ALLOWED_KINDS = {"editor", "connector", "ai-agent", "external-app"}
_ALLOWED_STATUSES = {
    "workspace-support", "workspace-extension", "instruction-support",
    "external-connector", "external-tool-only", "planned-adapter",
}


def load_registry() -> dict[str, Any]:
    """Load and validate the packaged integration directory."""
    try:
        data = json.loads(_REGISTRY.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"Cannot load Aura integrations directory: {exc}") from exc
    if not isinstance(data, dict) or data.get("schema_version") != 1 or not isinstance(data.get("apps"), list):
        raise ValueError("Unsupported or invalid integrations directory schema")
    seen: set[str] = set()
    for entry in data["apps"]:
        if not isinstance(entry, dict) or not all(
            isinstance(entry.get(key), str) and entry[key]
            for key in ("id", "name", "category", "kind", "status", "summary")
        ):
            raise ValueError("Every integration needs id, name, category, kind, status, and summary")
        if not _ID_PATTERN.fullmatch(entry["id"]):
            raise ValueError(f"Invalid integration ID: {entry['id']}")
        if entry["id"] in seen:
            raise ValueError(f"Duplicate integration ID: {entry['id']}")
        seen.add(entry["id"])
        if entry["kind"] not in _ALLOWED_KINDS:
            raise ValueError(f"Unknown integration kind for {entry['id']}: {entry['kind']}")
        if entry["status"] not in _ALLOWED_STATUSES:
            raise ValueError(f"Unknown integration status for {entry['id']}: {entry['status']}")
        for field in ("capabilities", "limitations"):
            if not isinstance(entry.get(field), list) or not all(
                isinstance(item, str) and item for item in entry[field]
            ):
                raise ValueError(f"Integration {entry['id']} must define a string array for {field}")
        if "docs" in entry and (not isinstance(entry["docs"], str) or entry["docs"].startswith("/")):
            raise ValueError(f"Integration {entry['id']} has an invalid documentation path")
    return data


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="aura apps", description="Explore Aura's app and integration directory.")
    sub = parser.add_subparsers(dest="command", required=True)
    listing = sub.add_parser("list", help="List known apps and integrations")
    listing.add_argument("--category", help="Filter by integration category")
    listing.add_argument("--status", help="Filter by integration status")
    listing.add_argument("--kind", help="Filter by integration kind")
    listing.add_argument("--search", help="Search names, IDs, descriptions, and capabilities")
    listing.add_argument("--json", action="store_true", help="Print machine-readable JSON")
    categories = sub.add_parser("categories", help="List integration categories")
    categories.add_argument("--json", action="store_true", help="Print machine-readable JSON")
    show = sub.add_parser("show", help="Show details for one integration")
    show.add_argument("id", help="Integration ID, for example blender or vscode")
    show.add_argument("--json", action="store_true", help="Print machine-readable JSON")
    args = parser.parse_args(argv)
    try:
        entries = load_registry()["apps"]
    except ValueError as exc:
        print(f"aura apps: {exc}", file=sys.stderr)
        return 1

    if args.command == "categories":
        counts: dict[str, int] = {}
        for entry in entries:
            counts[entry["category"]] = counts.get(entry["category"], 0) + 1
        if args.json:
            print(json.dumps(counts, indent=2, sort_keys=True))
            return 0
        for category, count in sorted(counts.items()):
            print(f"{category:<24} {count}")
        print(f"\n{len(counts)} categories; {len(entries)} integrations.")
        return 0

    if args.command == "list":
        selected = [
            entry for entry in entries
            if (not args.category or entry["category"] == args.category)
            and (not args.status or entry["status"] == args.status)
            and (not args.kind or entry["kind"] == args.kind)
            and (
                not args.search
                or args.search.casefold() in " ".join([
                    entry["id"], entry["name"], entry["summary"], *entry["capabilities"]
                ]).casefold()
            )
        ]
        if args.json:
            print(json.dumps(selected, indent=2))
            return 0
        if not selected:
            print("No integrations match those filters.")
            return 0
        for entry in selected:
            print(f'{entry["id"]:<24} {entry["name"]} [{entry["status"]}]')
        print(f"\n{len(selected)} integration(s). Use 'aura apps show ID' for details.")
        return 0

    entry = next((item for item in entries if item["id"] == args.id.lower()), None)
    if entry is None:
        print(f"Unknown integration '{args.id}'. Run 'aura apps list'.", file=sys.stderr)
        return 2
    if args.json:
        print(json.dumps(entry, indent=2))
        return 0
    print(f'{entry["name"]} ({entry["id"]})')
    print(f'Category: {entry["category"]} | Type: {entry["kind"]} | Status: {entry["status"]}')
    print(entry["summary"])
    print("Capabilities:")
    for item in entry["capabilities"]:
        print(f"  - {item}")
    print("Limitations:")
    for item in entry["limitations"]:
        print(f"  - {item}")
    print(f'Documentation: {entry.get("docs", "docs/apps-plugins-connectors.md")}')
    return 0
