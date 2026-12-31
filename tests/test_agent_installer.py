"""Tests for installing Aura instructions into AI coding-agent workspaces."""
from pathlib import Path
import re

import pytest

from aura import Interpreter
from aura.agent import ADAPTERS, DOMAIN_SKILLS, SKILL_PROVIDERS, _content, install, main


def test_install_all_agent_instruction_formats(tmp_path: Path):
    written, skipped = install(tmp_path, ["all"])
    assert len(written) == len(set(ADAPTERS.values()))
    assert skipped == []
    assert (tmp_path / "AGENTS.md").is_file()
    assert (tmp_path / "CLAUDE.md").is_file()
    assert (tmp_path / ".github/copilot-instructions.md").is_file()
    assert (tmp_path / ".cursor/rules/aura.mdc").is_file()
    assert (tmp_path / ".agents/skills/aura-language/SKILL.md").is_file()
    assert (tmp_path / ".claude/skills/aura-language/SKILL.md").is_file()
    assert (tmp_path / ".github/skills/aura-language/SKILL.md").is_file()
    for provider, directory in SKILL_PROVIDERS.items():
        for skill_name in DOMAIN_SKILLS:
            assert (tmp_path / directory / skill_name / "SKILL.md").is_file()
    skill = (tmp_path / ".agents/skills/aura-language/SKILL.md").read_text(encoding="utf-8")
    assert "## Not implemented" in skill
    assert "python -m aura path/to/file.aura" in skill
    assert "Do not silently replace Aura with Python" in (tmp_path / "AGENTS.md").read_text()


def test_install_codex_alias_only_writes_shared_agents_file(tmp_path: Path):
    written, skipped = install(tmp_path, ["codex"])
    assert "AGENTS.md" in written
    assert ".agents/skills/aura-language/SKILL.md" in written
    assert all(f".agents/skills/{name}/SKILL.md" in written for name in DOMAIN_SKILLS)
    assert len(written) == 2 + len(DOMAIN_SKILLS)
    assert skipped == []
    assert not (tmp_path / "CLAUDE.md").exists()


def test_existing_agent_instructions_are_preserved_by_default(tmp_path: Path):
    existing = tmp_path / "AGENTS.md"
    existing.write_text("my existing instructions", encoding="utf-8")
    written, skipped = install(tmp_path, ["agents"])
    assert written == []
    assert skipped == ["AGENTS.md"]
    assert existing.read_text(encoding="utf-8") == "my existing instructions"


def test_force_replaces_existing_agent_instructions(tmp_path: Path):
    existing = tmp_path / "AGENTS.md"
    existing.write_text("old", encoding="utf-8")
    written, skipped = install(tmp_path, ["agents"], force=True)
    assert written == ["AGENTS.md"]
    assert skipped == []
    assert "Aura project instructions" in existing.read_text(encoding="utf-8")


def test_install_selected_multiple_agents_without_duplicates(tmp_path: Path):
    written, skipped = install(tmp_path, ["claude", "claude", "github-copilot"])
    assert "CLAUDE.md" in written
    assert ".claude/skills/aura-language/SKILL.md" in written
    assert ".github/copilot-instructions.md" in written
    assert all(f".claude/skills/{name}/SKILL.md" in written for name in DOMAIN_SKILLS)
    assert all(f".github/skills/{name}/SKILL.md" in written for name in DOMAIN_SKILLS)
    assert skipped == []


def test_unknown_agent_is_rejected(tmp_path: Path):
    with pytest.raises(ValueError, match="Unknown agent"):
        install(tmp_path, ["made-up-ai"])


def test_missing_target_directory_is_rejected(tmp_path: Path):
    with pytest.raises(ValueError, match="does not exist"):
        install(tmp_path / "missing", ["all"])


def test_cli_installs_and_lists_supported_agents(tmp_path: Path, capsys):
    assert main(["install", str(tmp_path), "--tools", "claude,cursor"]) == 0
    output = capsys.readouterr().out
    assert "Installed: CLAUDE.md" in output
    assert "Installed: .cursor/rules/aura.mdc" in output
    assert main(["list"]) == 0
    assert "windsurf" in capsys.readouterr().out


def test_cli_reports_invalid_agent_without_crashing(tmp_path: Path, capsys):
    assert main(["install", str(tmp_path), "--tools", "unknown"]) == 2
    assert "Unknown agent" in capsys.readouterr().err


def test_reusable_skill_example_executes_in_the_current_interpreter():
    skill = _content("agents-skill")
    match = re.search(r"```aura\s*(.*?)\s*```", skill, re.DOTALL)
    assert match is not None
    program = match.group(1)
    output = []
    Interpreter(output=output.append).run(program)
    assert output == ["key", "potion", "torch", "Ari 13"]


def test_checked_in_agent_skills_match_the_installer_template():
    root = Path(__file__).resolve().parents[1]
    for relative in (
        ".agents/skills/aura-language/SKILL.md",
        ".claude/skills/aura-language/SKILL.md",
        ".github/skills/aura-language/SKILL.md",
    ):
        assert (root / relative).read_text(encoding="utf-8") == _content("agents-skill")


def test_checked_in_domain_skills_match_all_provider_templates():
    root = Path(__file__).resolve().parents[1]
    for provider, directory in SKILL_PROVIDERS.items():
        for skill_name, expected in DOMAIN_SKILLS.items():
            path = root / directory / skill_name / "SKILL.md"
            if path.is_file():
                assert path.read_text(encoding="utf-8") == expected


def test_roblox_skill_distinguishes_luau_from_aura():
    skill = _content("codex-aura-roblox")
    assert "Roblox experiences run on **Luau**" in skill
    assert "Aura is a separate general-purpose language" in skill
    assert "Never put Aura syntax in a Roblox Script" in skill


def test_secret_handling_is_included_in_ai_tooling_skill():
    skill = _content("copilot-ai-tooling")
    assert "Never hard-code API keys" in skill
    assert "exclude .env files from version control" in skill



def test_all_aura_native_skillpacks_are_exported_to_provider_skill_directories(tmp_path: Path):
    from aura.skills import load_skill
    root = Path(__file__).resolve().parents[1]
    native_ids = {path.stem for path in (root / "aura" / "skillpacks").glob("*.aura")}
    assert len(native_ids) == 45
    assert native_ids - {"aura-language"} <= set(DOMAIN_SKILLS)
    for provider, directory in SKILL_PROVIDERS.items():
        written, skipped = install(tmp_path, [provider])
        assert skipped == []
        for skill_id in native_ids:
            path = tmp_path / directory / skill_id / "SKILL.md"
            content = path.read_text(encoding="utf-8")
            skill = load_skill(skill_id)
            assert f"name: {skill_id}" in content
            if skill_id in {"aura-language", "game-development"}:
                assert "## " in content
            else:
                assert skill["title"] in content
                assert "## Workflow" in content
                assert "## Guardrails" in content
            assert "## Workflow" in content
            assert "## Guardrails" in content
