"""Tests for the Aura-native test runner."""
from aura.testing import discover, main


def test_runner_executes_each_file_and_reports_failures(tmp_path, capsys):
    (tmp_path / "test_pass.aura").write_text('assert(2 + 2 == 4)\n', encoding="utf-8")
    (tmp_path / "test_fail.aura").write_text('assert(false, "expected failure")\n', encoding="utf-8")
    assert main([str(tmp_path)]) == 1
    captured = capsys.readouterr()
    assert "PASS:" in captured.out
    assert "1 passed, 1 failed" in captured.out
    assert "expected failure" in captured.err


def test_runner_default_suite_passes(capsys):
    assert main([]) == 0
    assert "2 passed, 0 failed" in capsys.readouterr().out


def test_runner_reports_missing_path(capsys, tmp_path):
    assert main([str(tmp_path / "missing")]) == 2
    assert "path does not exist" in capsys.readouterr().err


def test_runner_requires_aura_extension(tmp_path, capsys):
    file = tmp_path / "test.txt"
    file.write_text("not Aura", encoding="utf-8")
    assert main([str(file)]) == 2
    assert ".aura extension" in capsys.readouterr().err


def test_discovery_recursively_finds_and_deduplicates_files(tmp_path):
    nested = tmp_path / "nested"
    nested.mkdir()
    first = tmp_path / "test_first.aura"
    second = nested / "test_second.aura"
    first.write_text("assert(true)", encoding="utf-8")
    second.write_text("assert(true)", encoding="utf-8")
    assert discover([str(tmp_path), str(first)]) == sorted([first, second], key=lambda item: item.resolve().as_posix())


def test_runner_rejects_symlink_test_file(tmp_path, capsys):
    target = tmp_path / "target.aura"
    target.write_text("assert(true)", encoding="utf-8")
    link = tmp_path / "linked.aura"
    link.symlink_to(target)
    assert main([str(link)]) == 2
    assert "refusing symlink test path" in capsys.readouterr().err


def test_runner_reports_empty_test_directory(tmp_path, capsys):
    assert main([str(tmp_path)]) == 2
    assert "no .aura test files found" in capsys.readouterr().err
