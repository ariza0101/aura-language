"""Small, deterministic Aura source linter with conservative automatic fixes."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from pathlib import Path
import sys


@dataclass(frozen=True)
class LintIssue:
    line: int
    column: int
    code: str
    message: str

    def __str__(self) -> str:
        return f"{self.line}:{self.column}: {self.code} {self.message}"


def lint_source(source: str, *, max_line_length: int = 100,
                indent_size: int = 4) -> list[LintIssue]:
    """Return style diagnostics without executing or rewriting source."""
    if max_line_length < 1:
        raise ValueError("max_line_length must be positive")
    if indent_size < 1:
        raise ValueError("indent_size must be positive")
    issues: list[LintIssue] = []
    lines = source.splitlines()
    for number, raw in enumerate(lines, 1):
        content = raw.rstrip("\r\n")
        trimmed = content.rstrip(" \t")
        if trimmed != content:
            issues.append(LintIssue(number, len(trimmed) + 1, "AURA4001",
                                    "trailing whitespace"))
        prefix = content[:len(content) - len(content.lstrip(" \t"))]
        if "\t" in prefix:
            issues.append(LintIssue(number, 1, "AURA4002",
                                    "tabs are not allowed in indentation; use spaces"))
        elif prefix and len(prefix) % indent_size:
            issues.append(LintIssue(number, 1, "AURA4003",
                                    f"indentation must use multiples of {indent_size} spaces"))
        if len(content) > max_line_length:
            issues.append(LintIssue(number, max_line_length + 1, "AURA4004",
                                    f"line exceeds {max_line_length} characters"))
    if source and not source.endswith("\n"):
        issues.append(LintIssue(len(lines), len(lines[-1]) + 1, "AURA4005",
                                "file must end with a newline"))
    return issues


def fix_source(source: str) -> str:
    """Apply only safe whitespace fixes: trim line ends and add a final newline."""
    if not source:
        return source
    lines = source.splitlines()
    cleaned = [line.rstrip(" \t\r") for line in lines]
    return "\n".join(cleaned) + "\n"


def lint_file(path: str | Path, *, fix: bool = False) -> list[LintIssue]:
    """Lint a file and optionally apply conservative whitespace fixes."""
    source_path = Path(path)
    try:
        source = source_path.read_text(encoding="utf-8")
        if fix:
            corrected = fix_source(source)
            if corrected != source:
                source_path.write_text(corrected, encoding="utf-8")
            source = corrected
        return lint_source(source)
    except (OSError, UnicodeError, ValueError) as exc:
        raise OSError(f"{source_path}: {exc}") from exc


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="aura lint",
        description="Check Aura source style without executing it.",
    )
    parser.add_argument("--fix", action="store_true",
                        help="trim trailing whitespace and add a missing final newline")
    parser.add_argument("files", nargs="+", metavar="FILE.aura")
    args = parser.parse_args(argv)
    failed = False
    for filename in args.files:
        try:
            issues = lint_file(filename, fix=args.fix)
        except OSError as exc:
            print(f"aura lint: FAIL: {exc}", file=sys.stderr)
            failed = True
            continue
        if issues:
            failed = True
            for issue in issues:
                print(f"{filename}:{issue}", file=sys.stderr)
        else:
            suffix = " (safe fixes applied)" if args.fix else ""
            print(f"aura lint: OK: {filename}{suffix}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
