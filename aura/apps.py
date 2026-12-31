"""Inspect Aura's app, plugin, and connector directory."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys
from typing import Any

_REGISTRY = Path(__file__).with_name("integrations.json")


def load_registry() -> dict[str, Any]:
    """Load and minimally validate the packaged integration directory."""
    try:
        data = json.loads(_REGISTRY.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"Cannot load Aura integrations directory: {exc}") from exc
    if data.get("schema_version") != 1 or not isinstance(data.get("apps"), list):
        raise ValueError("Unsupported or invalid integrations directory schema")
    seen: set[str] = set()
    for entry in data["apps"]:
        if not isinstance(entry, dict) or not all(
            isinstance(entry.get(key), str) and entry[key]
            for key in ("id", "name", "category", "kind", "status", "summary")
        ):
            raise ValueError("Every integration needs id, name, category, kind, status, and summary")
        if entry["id"] in seen:
            raise ValueError(f"Duplicate integration id: {entry['id']}")
        seen.add(entry["id"])
        if not isinstance(entry.get("capabilities"), list) or not isinstance(entry.get("limitations"), list):
            raise ValueError(f"Integration {entry['id']} must define capabilities and limitations")
    return data


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="aura apps", description="Explore Aura's app and integration directory.")
    sub = parser.add_subparsers(dest="command", required=True)
    listing = sub.add_parser("list", help="List known apps and integrations")
    listing.add_argument("--category", help="Filter by category")
    listing.add_argument("--status", help="Filter by integration status")
    listing.add_argument("--kind", help="Filter by integration kind")
    listing.add_argument("--search", help="Search names, IDs, descriptions, and capabilities")
    sub.add_parser("categories", help="List integration categories")
    show = sub.add_parser("show", help="Show details for one integration")
    show.add_argument("id", help="Integration ID, for example blender or vscode")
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
