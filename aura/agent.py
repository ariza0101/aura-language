"""Install Aura's shared instructions into coding-agent workspaces."""
from __future__ import annotations

import argparse
from pathlib import Path
import sys

SKILL_GUIDE = """---
name: aura-language
description: Write, explain, test, and maintain programs in the Aura programming language. Use when a task mentions Aura, .aura files, or this Aura repository.
---

# Aura language skill

## Learn the actual language before coding
Read the repository's docs/language.md, docs/language-specification.md, aura.json, and tests/test_language.py. The formal specification documents the exact 0.1 semantics. Check examples/collections.aura,
examples/game_inventory.aura, and examples/media_timeline.aura. The checked-in
interpreter and tests are authoritative; roadmap documents are not implementation.

## Runtime
Aura currently runs on a Python 3.10+ tree-walking interpreter.

- Run a file: python -m aura path/to/file.aura
- Browse integrations: python -m aura apps list
- Inspect an integration: python -m aura apps show blender
- Learn Aura: read docs/learn-aura.md and run examples/academy/01-hello.aura through 07-mini-project.aura
- Check runtime: python -m aura doctor
- Interactive shell: python -m aura
- Install package: python -m pip install "git+https://github.com/ariza0101/aura-language.git"
- Run repository tests: python -m pytest -q

## Implemented language basics
- Values: integers, floats, strings, booleans, nil, arrays, and maps.
- Variables: let name = expression; reassign existing names with name = expression.
- Operators: + - * / %, comparisons, and/or/not/!.
- Control flow: if/else, while, for name in iterable, break, continue.
- Functions: fn name(parameters) { ... }, return, recursion, and closures.
- Arrays: [value, ...], zero-based indexing, nested indexing, indexed assignment.
- Maps: {key: value, ...}, key indexing, adding/replacing entries with indexed assignment.
- Built-ins: print, input, len, type, str, int, float, range, abs, min, max,
  sqrt, append, pop, keys, values, and has.

## Learn Aura step by step
Read docs/learn-aura.md and execute every lesson in examples/academy/. Start with 01-hello.aura, then values, decisions, loops, functions, collections, and the mini project. Do not skip running the examples.

## Apps and integrations
Use `python -m aura apps list`, `python -m aura apps list --search TERM --json`, and `python -m aura apps show ID` to inspect the 328-entry directory. Read docs/apps-plugins-connectors.md. Create and validate manifests with `aura plugin init|validate` and `aura connector init|validate`; consult docs/plugin-and-connector-development.md and schemas/. These commands only scaffold and validate metadata: they do not load plugins, install apps, or call external connectors. Status labels are authoritative: an external app or planned adapter is not a working Aura connector.

## Small valid example
```aura
let inventory = ["key", "potion"]
append(inventory, "torch")
let player = {"name": "Ari", "score": 12}
player["score"] = player["score"] + 1

for item in inventory {
    print(item)
}
print(player["name"], player["score"])
```

## Syntax rules
- Comments begin with #.
- Statements are separated by a newline or semicolon.
- Blocks use braces.
- Arrays use square brackets; maps use key: value pairs inside braces.
- Functions use fn, not Python's def.
- Variables are introduced with let; assignment updates an existing variable.
- Use only syntax that the current language reference and tests demonstrate.

## Engineering requirements
1. Inspect implementation and tests before editing.
2. Make one coherent, complete change at a time.
3. Add tests for normal behavior, invalid input, edge cases, and regressions.
4. Add a runnable .aura example and update docs for user-facing syntax.
5. Run compileall, pip check, the full pytest suite, CLI help, doctor, and relevant examples.
6. Fix failures; never skip tests or claim unrun tests passed.
7. Clearly distinguish implemented behavior from roadmap goals.

## Not implemented
Classes, module imports, static type checking, a bytecode VM, native compiler,
language server, game engine, Blender integration, video editor, and AI model
training are not implemented by this runtime. Game-inventory and media-timeline
examples demonstrate ordinary data logic only. Do not claim they create or edit
games, videos, Blender scenes, or trained models.

## Licensing and project policies
The repository currently uses the MIT License. Read LICENSE, docs/legal-and-release-policy.md, SECURITY.md, THIRD_PARTY_NOTICES.md, and TRADEMARKS.md before making release, dependency, asset, or security claims. The MIT licence does not grant rights to third-party products/assets or guarantee immunity from legal claims. The Aura name has not been trademark-cleared.

## Safety and execution
The interpreter is not a security sandbox. Do not run untrusted programs as if
they were isolated. Do not invent APIs for unavailable integrations.
"""

AGENT_GUIDE = """# Aura project instructions for AI coding agents

You are working in a project that uses the Aura programming language.

## Before coding
1. Read the Aura language reference at https://github.com/ariza0101/aura-language/blob/main/docs/language.md
2. Read the project overview at https://github.com/ariza0101/aura-language/blob/main/README.md
3. Check the current runtime and feature status in the Aura repository. Do not assume roadmap items are implemented.
4. Use Aura syntax for .aura programs. Do not silently replace Aura with Python.

## Required engineering loop
- Inspect existing code and tests before changing anything.
- Make one complete, focused change at a time.
- Add regression tests for successful and invalid cases.
- Add or update a runnable .aura example and documentation for user-facing features.
- Run the full test suite and every relevant validation command.
- Fix failures; never skip or weaken tests to obtain a green result.
- Report exactly what ran, what passed, what failed, and what remains unsupported.

## Current reality
Aura is an experimental Python-hosted tree-walking interpreter. It is not a native
compiler, bytecode VM, game engine, Blender replacement, video editor, or AI model
trainer. Integrate external tools only through real, tested APIs and clearly label
mock or unavailable functionality.

## Useful commands
- Install from GitHub: python -m pip install "git+https://github.com/ariza0101/aura-language.git"
- Run a program: python -m aura path/to/program.aura
- Check runtime: python -m aura doctor
- Run tests from the cloned repository: python -m pytest -q

When the Aura repository is available, use its root AGENTS.md, aura.json, and
docs/language.md as the authoritative project-specific instructions.
"""

ADAPTERS: dict[str, str] = {
    "agents": "AGENTS.md",
    "agents-skill": ".agents/skills/aura-language/SKILL.md",
    "claude-skill": ".claude/skills/aura-language/SKILL.md",
    "claude": "CLAUDE.md",
    "gemini": "GEMINI.md",
    "copilot": ".github/copilot-instructions.md",
    "cursor": ".cursor/rules/aura.mdc",
    "aider": ".aider.conf.yml",
    "roo": ".roo/rules/aura.md",
    "cline": ".clinerules/01-aura.md",
    "windsurf": ".windsurf/rules/aura.md",
    "continue": ".continue/rules/aura.md",
    "llms": "llms.txt",
}
ALIASES = {"codex": ("agents", "agents-skill"), "chatgpt": ("agents", "agents-skill"), "claude": ("claude", "claude-skill"), "github-copilot": ("copilot",)}


def _content(tool: str) -> str:
    if tool in ("agents-skill", "claude-skill"):
        return SKILL_GUIDE
    if tool == "agents":
        return AGENT_GUIDE
    if tool == "aider":
        return "read:\n  - AGENTS.md\n"
    if tool == "llms":
        return (
            "# Aura\n\n"
            "Aura is an experimental Python-hosted tree-walking programming language.\n"
            "Read AGENTS.md and docs/language.md before writing Aura code.\n"
            "Repository: https://github.com/ariza0101/aura-language\n"
            "Do not claim planned features are implemented. Test every change.\n"
        )
    titles = {
        "claude": "Claude Code", "gemini": "Gemini CLI",
        "copilot": "GitHub Copilot", "cursor": "Cursor",
        "roo": "Roo Code", "cline": "Cline",
        "windsurf": "Windsurf", "continue": "Continue",
    }
    return (
        f"# {titles[tool]}: Aura project rules\n\n"
        "Follow the shared instructions in the repository-root AGENTS.md. "
        "Read README.md, aura.json, and docs/language.md before writing Aura code. "
        "Use implemented Aura syntax only, add tests and examples for changes, "
        "run the full test suite, fix failures, and never claim roadmap features work.\n"
    )


def install(target: Path, requested: list[str], force: bool = False) -> tuple[list[str], list[str]]:
    """Install selected instruction files; return (written, skipped) paths."""
    if not target.exists() or not target.is_dir():
        raise ValueError(f"Target directory does not exist: {target}")

    selected: list[str] = []
    for name in requested:
        if name == "all":
            selected = list(ADAPTERS)
            break
        expanded = ALIASES.get(name, (name,))
        for canonical in expanded:
            if canonical not in ADAPTERS:
                raise ValueError(f"Unknown agent '{name}'. Choose: all, " + ", ".join(ADAPTERS))
            if canonical not in selected:
                selected.append(canonical)

    written: list[str] = []
    skipped: list[str] = []
    for tool in selected:
        relative = Path(ADAPTERS[tool])
        destination = target / relative
        if destination.exists() and not force:
            skipped.append(relative.as_posix())
            continue
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(_content(tool), encoding="utf-8", newline="\n")
        written.append(relative.as_posix())
    return written, skipped


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="aura agent",
        description="Install shared Aura coding instructions into an AI coding-agent workspace.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)
    install_parser = subparsers.add_parser("install", help="write instruction files into a project")
    install_parser.add_argument("directory", nargs="?", default=".", help="target project directory (default: current directory)")
    install_parser.add_argument("--tools", default="all", help="comma-separated tools or 'all' (default: all)")
    install_parser.add_argument("--force", action="store_true", help="replace existing instruction files")
    subparsers.add_parser("list", help="list supported agent instruction formats")
    args = parser.parse_args(argv)

    if args.command == "list":
        for name, path in ADAPTERS.items():
            print(f"{name:10} {path}")
        return 0

    try:
        names = [part.strip().lower() for part in args.tools.split(",") if part.strip()]
        if not names:
            raise ValueError("Select at least one agent with --tools")
        written, skipped = install(Path(args.directory), names, args.force)
    except (OSError, ValueError) as exc:
        print(f"aura agent: {exc}", file=sys.stderr)
        return 2

    for path in written:
        print(f"Installed: {path}")
    for path in skipped:
        print(f"Kept existing: {path} (use --force to replace)")
    print(f"Aura agent setup complete: {len(written)} written, {len(skipped)} kept.")
    print("This adds project instructions; it does not install AI apps or enable provider permissions.")
    return 0
