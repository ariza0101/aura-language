"""Install Aura's shared instructions into coding-agent workspaces."""
from __future__ import annotations

import argparse
from pathlib import Path
import sys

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
ALIASES = {"codex": "agents", "chatgpt": "agents", "github-copilot": "copilot"}


def _content(tool: str) -> str:
    if tool == "agents":
        return AGENT_GUIDE
    if tool == "aider":
        return "read:\n  - AGENTS.md\n  - README.md\n  - docs/language.md\n"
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
        canonical = ALIASES.get(name, name)
        if canonical == "all":
            selected = list(ADAPTERS)
            break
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
