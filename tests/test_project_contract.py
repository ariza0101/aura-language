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


def test_module_imports_are_registered_and_documented():
    manifest = json.loads((ROOT / "aura.json").read_text(encoding="utf-8"))
    implemented = set(manifest["implemented_features"])
    planned = set(manifest["not_implemented_yet"])
    assert {"file_based_module_imports", "relative_module_resolution",
            "module_namespaces", "module_cache_and_cycle_detection"} <= implemented
    assert "module_imports" not in planned
    assert "examples/modules/main.aura" in manifest["examples"]
    assert (ROOT / "examples/modules/main.aura").is_file()
    assert "## Modules" in (ROOT / "docs/language-specification.md").read_text(encoding="utf-8")


def test_module_example_runs_through_cli(capsys):
    from aura import main
    assert main(["examples/modules/main.aura"]) == 0
    output = capsys.readouterr().out
    assert "Square of 9: 81" in output
    assert "Area of radius-2 circle: 12.56636" in output



def test_aura_native_skillpacks_are_packaged_and_documented():
    import json
    from pathlib import Path

    root = Path(__file__).resolve().parents[1]
    manifest = json.loads((root / "aura.json").read_text(encoding="utf-8"))
    skill_files = list((root / "aura" / "skillpacks").glob("*.aura"))
    assert len(skill_files) == 45
    assert "aura_native_skillpacks" in manifest["implemented_features"]
    assert "aura skill list" in (root / "README.md").read_text(encoding="utf-8")
    assert (root / "docs" / "ai-skill-library.md").is_file()
    assert "45 reusable skill packs" in (root / "docs" / "ai-skill-library.md").read_text(encoding="utf-8")
