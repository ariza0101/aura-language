"""Parse Aura source files without executing their contents.

This is a syntax check, not a static type checker or security scanner.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

from . import AuraError, Lexer, Parser


def check_source(source: str, source_name: str = "<stdin>", *, type_check: bool = False) -> None:
    """Parse in-memory Aura source without evaluating any statements."""
    try:
        Parser(Lexer(source).scan()).program()
        if type_check:
            from .typecheck import check_types
            check_types(source, source_name)
    except AuraError as exc:
        raise AuraError(
            f"{source_name}: {exc}",
            code=exc.code,
            phase=exc.phase,
            line=exc.line,
            column=exc.column,
            source=source_name,
        ) from exc


def check_file(path: str | Path, *, type_check: bool = False) -> None:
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
    check_source(source, str(source_path), type_check=type_check)


def _result(filename: str, *, type_check: bool = False) -> dict:
    """Return one stable machine-readable result for a source file or stdin."""
    if filename == "-":
        try:
            check_source(sys.stdin.read(), type_check=type_check)
        except AuraError as exc:
            return {"file": "-", "ok": False, "diagnostics": [exc.to_dict()]}
        return {"file": "-", "ok": True, "diagnostics": []}
    try:
        check_file(filename, type_check=type_check)
    except AuraError as exc:
        return {"file": filename, "ok": False, "diagnostics": [exc.to_dict()]}
    return {"file": filename, "ok": True, "diagnostics": []}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="aura check",
        description="Parse Aura files or standard input without executing them.",
    )
    parser.add_argument(
        "--types", action="store_true",
        help="also run conservative static type inference without execution",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="emit one machine-readable JSON report for all inputs",
    )
    parser.add_argument(
        "files",
        nargs="+",
        metavar="FILE.aura",
        help="Aura source file; use - to read source from standard input",
    )
    args = parser.parse_args(argv)
    if args.files.count("-") > 1:
        parser.error("standard input ('-') may only be specified once")

    results = [_result(filename, type_check=args.types) for filename in args.files]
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
