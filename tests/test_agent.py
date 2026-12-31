"""Tests for the Aura coding-agent instruction installer."""
from pathlib import Path

import pytest

from aura import main as aura_main
from aura.agent import ADAPTERS, DOMAIN_SKILLS, install, main as agent_main


def test_install_all_agent_instruction_formats(tmp_path):
    written, skipped = install(tmp_path, ["all"])
    assert len(written) == len(ADAPTERS)
    assert skipped == []
    for relative in ADAPTERS.values():
        assert (tmp_path / relative).is_file()


def test_installer_preserves_existing_files_by_default(tmp_path):
    existing = tmp_path / "AGENTS.md"
    existing.write_text("my existing rules", encoding="utf-8")
    written, skipped = install(tmp_path, ["agents", "claude"])
    assert existing.read_text(encoding="utf-8") == "my existing rules"
    assert "AGENTS.md" in skipped
    assert "CLAUDE.md" in written


def test_installer_force_replaces_existing_file(tmp_path):
    existing = tmp_path / "AGENTS.md"
    existing.write_text("old", encoding="utf-8")
    written, skipped = install(tmp_path, ["agents"], force=True)
    assert written == ["AGENTS.md"]
    assert skipped == []
    assert "Aura project instructions" in existing.read_text(encoding="utf-8")


def test_installer_supports_agent_aliases(tmp_path):
    written, skipped = install(tmp_path, ["codex", "github-copilot", "chatgpt"])
    assert skipped == []
    assert "AGENTS.md" in written
    assert ".agents/skills/aura-language/SKILL.md" in written
    assert ".github/copilot-instructions.md" in written
    assert ".github/skills/aura-language/SKILL.md" in written
    assert all(f".agents/skills/{name}/SKILL.md" in written for name in DOMAIN_SKILLS)
    assert all(f".github/skills/{name}/SKILL.md" in written for name in DOMAIN_SKILLS)
    assert len(written) == 2 + 2 * len(DOMAIN_SKILLS)


def test_installer_rejects_unknown_agent(tmp_path):
    with pytest.raises(ValueError, match="Unknown agent"):
        install(tmp_path, ["not-a-real-agent"])


def test_installer_requires_existing_directory(tmp_path):
    with pytest.raises(ValueError, match="Target directory does not exist"):
        install(tmp_path / "missing", ["all"])


def test_agent_cli_lists_supported_formats(capsys):
    assert agent_main(["list"]) == 0
    output = capsys.readouterr().out
    assert "claude" in output
    assert "windsurf" in output
    assert "continue" in output


def test_agent_cli_installs_selected_formats(tmp_path, capsys):
    assert agent_main(["install", str(tmp_path), "--tools", "codex,claude"]) == 0
    output = capsys.readouterr().out
    assert f"{4 + 2 * len(DOMAIN_SKILLS)} written" in output
    assert (tmp_path / "AGENTS.md").is_file()
    assert (tmp_path / "CLAUDE.md").is_file()
    assert (tmp_path / ".agents/skills/aura-language/SKILL.md").is_file()
    assert (tmp_path / ".claude/skills/aura-language/SKILL.md").is_file()


def test_aura_cli_routes_agent_subcommands(tmp_path, capsys):
    assert aura_main(["agent", "install", str(tmp_path), "--tools", "gemini"]) == 0
    assert "1 written" in capsys.readouterr().out
    assert (tmp_path / "GEMINI.md").is_file()


def test_agent_installer_does_not_overwrite_without_force(tmp_path, capsys):
    (tmp_path / "CLAUDE.md").write_text("custom", encoding="utf-8")
    assert agent_main(["install", str(tmp_path), "--tools", "claude"]) == 0
    assert (tmp_path / "CLAUDE.md").read_text(encoding="utf-8") == "custom"
    assert "1 kept" in capsys.readouterr().out


def test_installer_generates_reusable_codex_and_claude_skills(tmp_path):
    written, skipped = install(tmp_path, ["agents-skill", "claude-skill"])
    assert skipped == []
    assert written == [
        ".agents/skills/aura-language/SKILL.md",
        ".claude/skills/aura-language/SKILL.md",
    ]
    for relative in written:
        content = (tmp_path / relative).read_text(encoding="utf-8")
        assert content.startswith("---\nname: aura-language\n")
        assert "tree-walking interpreter" in content
