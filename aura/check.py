"""Parse Aura source files without executing their contents.

This is a syntax check, not a static type checker or security scanner.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

from . import AuraError, Lexer, Parser


def check_file(path: str | Path) -> None:
    """Read and parse one Aura file without evaluating any statements."""
    source_path = Path(path)
    try:
        source = source_path.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        raise AuraError(
            f"Cannot read '{source_path}': {exc}",
            phase="io",
            source=str(source_path),
        ) from exc
    try:
        Parser(Lexer(source).scan()).program()
    except AuraError as exc:
        raise AuraError(
            f"{source_path}: {exc}",
            code=exc.code,
            phase=exc.phase,
            line=exc.line,
            column=exc.column,
            source=str(source_path),
        ) from exc


def _result(filename: str) -> dict:
    """Return one stable machine-readable result for a source file."""
    try:
        check_file(filename)
    except AuraError as exc:
        return {"file": filename, "ok": False, "diagnostics": [exc.to_dict()]}
    return {"file": filename, "ok": True, "diagnostics": []}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="aura check",
        description="Parse Aura files without executing them.",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="emit one machine-readable JSON report for all files",
    )
    parser.add_argument("files", nargs="+", metavar="FILE.aura")
    args = parser.parse_args(argv)

    results = [_result(filename) for filename in args.files]
    failed = any(not result["ok"] for result in results)
    if args.json:
        print(json.dumps({"files": results}, ensure_ascii=False, indent=2))
    else:
        for result in results:
            if result["ok"]:
                print(f"aura check: OK: {result['file']}")
            else:
                for diagnostic in result["diagnostics"]:
                    print(
                        f"aura check: FAIL: {diagnostic['message']}",
                        file=sys.stderr,
                    )
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
