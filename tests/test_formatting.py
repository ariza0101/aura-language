from pathlib import Path

import pytest

from aura import AuraError, main
from aura.formatting import format_file, format_source


def test_format_source_indents_nested_blocks_and_is_idempotent():
    source = 'fn greet(name) {\nprint("hello " + name)\nif true {\nprint("yes")\n}\n}\n'
    expected = 'fn greet(name) {\n    print("hello " + name)\n    if true {\n        print("yes")\n    }\n}\n'
    formatted = format_source(source)
    assert formatted == expected
    assert format_source(formatted) == formatted


def test_formatter_ignores_braces_inside_strings_and_comments():
    source = 'fn show() {\nprint("} {") # }\nprint("ok")\n}\n'
    expected = 'fn show() {\n    print("} {") # }\n    print("ok")\n}\n'
    assert format_source(source) == expected


def test_formatter_preserves_blank_lines_and_final_newline():
    source = 'fn run() {\n\nprint(1)\n}\n'
    assert format_source(source) == 'fn run() {\n\n    print(1)\n}\n'
    assert not format_source('print(1)').endswith('\n')


def test_formatter_rejects_invalid_source_before_changing_file(tmp_path):
    path = tmp_path / "broken.aura"
    path.write_text("let x = }\n", encoding="utf-8")
    with pytest.raises(AuraError):
        format_file(path)
    assert path.read_text(encoding="utf-8") == "let x = }\n"


def test_format_file_check_mode_and_write_mode(tmp_path):
    path = tmp_path / "program.aura"
    path.write_text("fn f() {\nprint(1)\n}\n", encoding="utf-8")
    assert format_file(path, check=True) is False
    assert format_file(path) is True
    assert format_file(path, check=True) is True


def test_fmt_cli_check_reports_unformatted_files(tmp_path, capsys):
    path = tmp_path / "program.aura"
    path.write_text("fn f() {\nprint(1)\n}\n", encoding="utf-8")
    assert main(["fmt", "--check", str(path)]) == 1
    assert "NEEDS FORMAT" in capsys.readouterr().err
    assert main(["fmt", str(path)]) == 0
    assert main(["fmt", "--check", str(path)]) == 0
