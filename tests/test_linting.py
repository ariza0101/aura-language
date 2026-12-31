import pytest

from aura import main
from aura.linting import LintIssue, fix_source, lint_file, lint_source


def test_lint_source_reports_trailing_whitespace_and_missing_newline():
    issues = lint_source("let x = 1  ")
    assert [(item.code, item.line) for item in issues] == [
        ("AURA4001", 1), ("AURA4005", 1)
    ]


def test_lint_source_reports_tabs_bad_indent_and_long_lines():
    issues = lint_source("\tprint(1)\n  print(2)\n" + "x" * 101 + "\n")
    assert [item.code for item in issues] == ["AURA4002", "AURA4003", "AURA4004"]


def test_lint_source_accepts_clean_source():
    assert lint_source('fn add(a, b) {\n    return a + b\n}\n') == []


def test_fix_source_only_changes_trailing_whitespace_and_final_newline():
    assert fix_source("let x = 1  \nprint(x)\t") == "let x = 1\nprint(x)\n"
    assert fix_source("") == ""


def test_lint_file_fix_is_conservative_and_idempotent(tmp_path):
    path = tmp_path / "main.aura"
    path.write_text("let x = 1  ", encoding="utf-8")
    assert lint_file(path)
    assert lint_file(path, fix=True) == []
    assert path.read_text(encoding="utf-8") == "let x = 1\n"
    assert lint_file(path, fix=True) == []


def test_lint_cli_reports_issues_and_applies_safe_fixes(tmp_path, capsys):
    path = tmp_path / "main.aura"
    path.write_text("print(1) ", encoding="utf-8")
    assert main(["lint", str(path)]) == 1
    assert "AURA4001" in capsys.readouterr().err
    assert main(["lint", "--fix", str(path)]) == 0
    assert "OK:" in capsys.readouterr().out
