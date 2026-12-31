from aura.check import check_file, check_source, main
from aura import AuraError
import json
import pytest


def test_check_file_accepts_valid_source_without_running_it(tmp_path):
    path = tmp_path / "valid.aura"
    path.write_text('print("this must not execute")\nlet answer = 40 + 2\n', encoding="utf-8")
    check_file(path)


def test_check_file_rejects_invalid_source_with_path_and_location(tmp_path):
    path = tmp_path / "invalid.aura"
    path.write_text("let answer =\n", encoding="utf-8")
    with pytest.raises(AuraError, match=r"invalid\.aura: \[1:13\]"):
        check_file(path)


def test_check_file_reports_missing_file(tmp_path):
    with pytest.raises(AuraError, match="Cannot read"):
        check_file(tmp_path / "missing.aura")


def test_check_source_reports_named_location():
    with pytest.raises(AuraError) as error:
        check_source("let value = }", "editor-buffer.aura")
    assert error.value.source == "editor-buffer.aura"
    assert error.value.phase == "syntax"
    assert error.value.line == 1


def test_check_cli_checks_multiple_files_and_returns_failure(tmp_path, capsys):
    valid = tmp_path / "valid.aura"
    invalid = tmp_path / "invalid.aura"
    valid.write_text("let value = 2\n", encoding="utf-8")
    invalid.write_text("let value = }\n", encoding="utf-8")
    assert main([str(valid), str(invalid)]) == 1
    captured = capsys.readouterr()
    assert "OK:" in captured.out
    assert "FAIL:" in captured.err


def test_check_cli_returns_success_for_all_valid_files(tmp_path, capsys):
    path = tmp_path / "ok.aura"
    path.write_text("fn add(a, b) { return a + b }\n", encoding="utf-8")
    assert main([str(path)]) == 0
    assert "OK:" in capsys.readouterr().out


def test_check_json_reports_success_and_diagnostic_metadata(tmp_path, capsys):
    valid = tmp_path / "valid.aura"
    invalid = tmp_path / "invalid.aura"
    valid.write_text("let value = 2\n", encoding="utf-8")
    invalid.write_text("let value = }\n", encoding="utf-8")

    assert main(["--json", str(valid), str(invalid)]) == 1
    report = json.loads(capsys.readouterr().out)

    assert report["files"][0] == {
        "file": str(valid), "ok": True, "diagnostics": []
    }
    diagnostic = report["files"][1]["diagnostics"][0]
    assert report["files"][1]["ok"] is False
    assert diagnostic["source"] == str(invalid)
    assert diagnostic["code"] == "AURA2000"
    assert diagnostic["phase"] == "syntax"
    assert diagnostic["line"] == 1
    assert diagnostic["column"] is not None


def test_check_json_reports_read_errors_without_tracebacks(tmp_path, capsys):
    missing = tmp_path / "missing.aura"
    assert main(["--json", str(missing)]) == 1
    report = json.loads(capsys.readouterr().out)
    diagnostic = report["files"][0]["diagnostics"][0]
    assert diagnostic["phase"] == "io"
    assert diagnostic["source"] == str(missing)
    assert "Cannot read" in diagnostic["message"]


def test_check_stdin_accepts_valid_source(monkeypatch, capsys):
    import io
    monkeypatch.setattr("sys.stdin", io.StringIO('let answer = 6 * 7\n'))
    assert main(["-"]) == 0
    assert "OK: -" in capsys.readouterr().out


def test_check_stdin_json_reports_syntax_error(monkeypatch, capsys):
    import io
    monkeypatch.setattr("sys.stdin", io.StringIO("let answer = }\n"))
    assert main(["--json", "-"]) == 1
    report = json.loads(capsys.readouterr().out)
    diagnostic = report["files"][0]["diagnostics"][0]
    assert diagnostic["source"] == "<stdin>"
    assert diagnostic["phase"] == "syntax"
    assert diagnostic["line"] == 1


def test_check_rejects_duplicate_stdin_arguments():
    with pytest.raises(SystemExit) as error:
        main(["-", "-"])
    assert error.value.code == 2


def test_check_types_accepts_valid_inferred_program():
    from aura.check import check_source
    check_source("""
let count = 3
let message = "Aura"
let values = [1, 2, count]
fn square(value) { return value * value }
for item in values { print(square(item)) }
print(message + " language")
""", type_check=True)


def test_check_types_rejects_known_incompatible_arithmetic():
    from aura.check import check_source
    with pytest.raises(AuraError, match="operator") as error:
        check_source('let count = 3\nlet message = "bad"\ncount + message', "types.aura", type_check=True)
    assert error.value.code == "AURA4001"
    assert error.value.phase == "type"
    assert error.value.source == "types.aura"


def test_check_types_rejects_invalid_array_index_type():
    from aura.check import check_source
    with pytest.raises(AuraError, match="array index must be a number"):
        check_source('let values = [1, 2]\nvalues["first"]', type_check=True)


def test_check_types_rejects_incompatible_array_assignment():
    from aura.check import check_source
    with pytest.raises(AuraError, match="cannot store string in an array of number"):
        check_source('let values = [1, 2]\nvalues[0] = "wrong"', type_check=True)


def test_check_cli_types_flag_reports_type_error(tmp_path, capsys):
    path = tmp_path / "type-error.aura"
    path.write_text('let count = 3\ncount - "three"\n', encoding="utf-8")
    assert main(["--types", str(path)]) == 1
    assert "operator '-'" in capsys.readouterr().err


def test_check_types_does_not_execute_source():
    from aura.check import check_source
    check_source('print("must not execute")', type_check=True)


def test_type_checker_accepts_every_built_in_aura_skillpack():
    from pathlib import Path
    from aura.check import check_file
    skill_dir = Path(__file__).resolve().parents[1] / "aura" / "skillpacks"
    skill_files = sorted(skill_dir.glob("*.aura"))
    assert len(skill_files) == 45
    for path in skill_files:
        check_file(path, type_check=True)
