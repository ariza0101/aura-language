"""Repository contract tests for Aura onboarding and documentation."""
import json
from pathlib import Path

from scripts.validate_project import ROOT, validate


def test_machine_readable_manifest_matches_package():
    manifest = json.loads((ROOT / "aura.json").read_text(encoding="utf-8"))
    pyproject = (ROOT / "pyproject.toml").read_text(encoding="utf-8")
    assert manifest["name"] == "Aura"
    assert manifest["version"] in pyproject
    assert manifest["runtime"]["minimum_python"] == "3.10"
    assert "tree-walking interpreter" in manifest["description"]


def test_agent_instruction_files_exist():
    for path in (
        "AGENTS.md", "CLAUDE.md", "GEMINI.md",
        ".github/copilot-instructions.md", ".cursor/rules/aura.mdc",
    ):
        assert (ROOT / path).is_file()


def test_manifest_does_not_claim_unimplemented_tools():
    manifest = json.loads((ROOT / "aura.json").read_text(encoding="utf-8"))
    planned = set(manifest["not_implemented_yet"])
    assert "game_engine" in planned
    assert "blender_integration" in planned
    assert "video_editor" in planned
    assert "native_compiler" in planned


def test_repository_contract_and_readme_links_are_valid():
    assert validate() == []
