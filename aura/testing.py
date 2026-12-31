"""Run Aura test scripts that use the built-in assert function."""
from __future__ import annotations

import argparse
from pathlib import Path
import sys

from . import AuraError, Interpreter


def discover(paths: list[str]) -> list[Path]:
    """Resolve explicit Aura files and recursively discover files in directories."""
    found: dict[Path, Path] = {}
    for raw_path in paths:
        path = Path(raw_path)
        if not path.exists():
            raise ValueError(f"path does not exist: {path}")
        if path.is_symlink():
            raise ValueError(f"refusing symlink test path: {path}")
        if path.is_file():
            if path.suffix != ".aura":
                raise ValueError(f"test file must use the .aura extension: {path}")
            candidates = [path]
        elif path.is_dir():
            candidates = sorted(path.rglob("*.aura"))
        else:
            raise ValueError(f"not a regular file or directory: {path}")
        for candidate in candidates:
            if candidate.is_symlink():
                raise ValueError(f"refusing symlink test file: {candidate}")
            resolved = candidate.resolve()
            found[resolved] = candidate
    return [found[key] for key in sorted(found, key=lambda item: item.as_posix())]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="aura test",
        description="Run Aura test scripts. Each file gets a fresh interpreter.",
    )
    parser.add_argument(
        "paths",
        nargs="*",
        metavar="PATH",
        help="Aura test file or directory (default: aura_tests)",
    )
    args = parser.parse_args(argv)
    try:
        files = discover(args.paths or ["aura_tests"])
    except (OSError, ValueError) as exc:
        print(f"aura test: {exc}", file=sys.stderr)
        return 2
    if not files:
        print("aura test: no .aura test files found", file=sys.stderr)
        return 2

    passed = 0
    failed = 0
    for path in files:
        captured: list[str] = []
        try:
            Interpreter(output=captured.append).run_file(path)
        except (AuraError, OSError, UnicodeError) as exc:
            failed += 1
            print(f"FAIL: {path}: {exc}", file=sys.stderr)
            for line in captured:
                print(f"  output: {line}")
        except Exception as exc:
            failed += 1
            print(f"FAIL: {path}: unexpected runtime error: {exc}", file=sys.stderr)
            for line in captured:
                print(f"  output: {line}")
        else:
            passed += 1
            print(f"PASS: {path}")

    print(f"Aura tests: {passed} passed, {failed} failed")
    return 1 if failed else 0
