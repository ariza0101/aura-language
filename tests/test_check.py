from aura.check import check_file, main
from aura import AuraError
import pytest


def test_check_file_accepts_valid_source_without_running_it(tmp_path):
    path = tmp_path / "valid.aura"
    path.write_text('print("this must not execute")\nlet answer = 40 + 2\n', encoding="utf-8")
    check_file(path)


def test_check_file_rejects_invalid_source_with_path_and_location(tmp_path):
    path = tmp_path / "invalid.aura"
    path.write_text("let answer =\n", encoding="utf-8")
    with pytest.raises(AuraError, match=r"invalid\.aura: \[1:14\]"):
        check_file(path)


def test_check_file_reports_missing_file(tmp_path):
    with pytest.raises(AuraError, match="Cannot read"):
        check_file(tmp_path / "missing.aura")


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
