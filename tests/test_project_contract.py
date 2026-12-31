"""Repository contract tests for Aura onboarding and documentation."""
import json
from scripts.validate_project import ROOT, readme_links, validate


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
        ".aider.conf.yml", ".roo/rules/aura.md", ".clinerules/01-aura.md",
        ".windsurf/rules/aura.md", ".continue/rules/aura.md", "llms.txt",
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


def test_readme_link_validator_discovers_documentation_links():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    links = readme_links(readme)
    assert len(links) >= 15
    assert "AGENTS.md" in links
    assert "docs/ai-agent-quickstart.md" in links


def test_vscode_workspace_configuration_is_valid_json():
    for path in (
        ".vscode/extensions.json",
        ".vscode/settings.json",
        ".vscode/tasks.json",
        ".vscode/launch.json",
    ):
        json.loads((ROOT / path).read_text(encoding="utf-8"))


def test_manifest_marks_collections_as_implemented():
    manifest = json.loads((ROOT / "aura.json").read_text(encoding="utf-8"))
    implemented = set(manifest["implemented_features"])
    planned = set(manifest["not_implemented_yet"])
    assert {"array_literals", "map_literals", "indexed_assignment"} <= implemented
    assert "array_literal_syntax" not in planned
    assert "map_literal_syntax" not in planned
    assert "examples/collections.aura" in manifest["examples"]
