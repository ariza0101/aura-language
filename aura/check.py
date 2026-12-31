"""Parse Aura source files without executing their contents.

This is a syntax check, not a static type checker or security scanner.
"""
from __future__ import annotations

import argparse
from pathlib import Path
import sys

from . import AuraError, Lexer, Parser


def check_file(path: str | Path) -> None:
    """Read and parse one Aura file without evaluating any statements."""
    source_path = Path(path)
    try:
        source = source_path.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        raise AuraError(f"Cannot read '{source_path}': {exc}") from exc
    try:
        Parser(Lexer(source).scan()).program()
    except AuraError as exc:
        raise AuraError(f"{source_path}: {exc}") from exc


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="aura check",
        description="Parse Aura files without executing them.",
    )
    parser.add_argument("files", nargs="+", metavar="FILE.aura")
    args = parser.parse_args(argv)
    failed = False
    for filename in args.files:
        try:
            check_file(filename)
        except AuraError as exc:
            print(f"aura check: FAIL: {exc}", file=sys.stderr)
            failed = True
        else:
            print(f"aura check: OK: {filename}")
    return 1 if failed else 0
