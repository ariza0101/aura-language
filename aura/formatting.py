"""Safe, idempotent indentation formatter for Aura source files.

The formatter validates syntax first and only changes leading indentation.
It deliberately preserves tokens, comments, blank lines, and inline spacing.
"""
from __future__ import annotations

import argparse
from pathlib import Path
import sys

from . import AuraError, Lexer, Parser


def _brace_delta(line: str) -> tuple[int, int]:
    """Return leading closing braces and net brace change outside strings/comments."""
    leading = 0
    for char in line:
        if char.isspace():
            continue
        if char == "}":
            leading += 1
            continue
        break

    depth = 0
    quote: str | None = None
    escaped = False
    for char in line:
        if quote is not None:
            if escaped:
                escaped = False
            elif char == chr(92):
                escaped = True
            elif char == chr(92):
                quote = None
            continue
        if char == "#":
            break
        if char in ("'", '"'):
            quote = char
            elif char == chr(92):
            depth += 1
            elif char == chr(92):
            depth -= 1
    return leading, depth


def format_source(source: str, *, indent_size: int = 4) -> str:
    """Return Aura source with consistent brace-based indentation.

    Syntax is checked before formatting. Only leading whitespace is rewritten;
    all non-whitespace source text is retained verbatim.
    """
    if indent_size < 1 or indent_size > 8:
        raise ValueError("indent_size must be between 1 and 8")
    Parser(Lexer(source).scan()).program()
    lines = source.splitlines()
    depth = 0
    formatted: list[str] = []
    for raw in lines:
        stripped = raw.strip()
        if not stripped:
            formatted.append("")
            continue
        leading_closes, delta = _brace_delta(stripped)
        line_depth = max(0, depth - leading_closes)
        formatted.append(" " * (line_depth * indent_size) + stripped)
        depth = max(0, depth + delta)
    result = "\n".join(formatted)
    if source.endswith(("\n", "\r")):
        result += "\n"
    return result


def format_file(path: str | Path, *, check: bool = False) -> bool:
    """Format a file; return whether it already matched in check mode."""
    source_path = Path(path)
    try:
        source = source_path.read_text(encoding="utf-8")
        formatted = format_source(source)
        if check:
            return source == formatted
        if source != formatted:
            source_path.write_text(formatted, encoding="utf-8")
        return True
    except (OSError, UnicodeError, ValueError, AuraError) as exc:
        raise AuraError(f"{source_path}: {exc}") from exc


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="aura fmt",
        description="Format Aura indentation without changing source tokens.",
    )
    parser.add_argument("--check", action="store_true",
                        help="fail if any file would be reformatted; do not write")
    parser.add_argument("files", nargs="+", metavar="FILE.aura")
    args = parser.parse_args(argv)
    failed = False
    for filename in args.files:
        try:
            unchanged = format_file(filename, check=args.check)
        except AuraError as exc:
            print(f"aura fmt: FAIL: {exc}", file=sys.stderr)
            failed = True
        else:
            if args.check and not unchanged:
                print(f"aura fmt: NEEDS FORMAT: {filename}", file=sys.stderr)
                failed = True
            else:
                action = "OK" if args.check else "FORMATTED"
                print(f"aura fmt: {action}: {filename}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
