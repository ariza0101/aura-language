"""Tests for Aura's app directory and runnable Academy lessons."""
import json
from pathlib import Path

from aura import Interpreter
from aura.apps import load_registry, main


ROOT = Path(__file__).resolve().parents[1]


def test_registry_is_valid_and_ids_are_unique():
    registry = load_registry()
    ids = [entry["id"] for entry in registry["apps"]]
    assert len(ids) >= 500
    assert len(ids) == len(set(ids))
    assert {"vscode", "blender", "github", "claude", "godot", "stride", "bevy", "o3de", "playwright", "ollama", "pytorch", "ffmpeg", "rojo", "wally", "roblox-ts", "luau-lsp", "stylua", "selene", "capcut", "after-effects", "canva", "gitleaks", "khan-academy"} <= set(ids)
    vscode = next(entry for entry in registry["apps"] if entry["id"] == "vscode")
    assert vscode["status"] == "workspace-extension"
    assert "TextMate syntax highlighting" in vscode["summary"]


def test_registry_is_packaged_json():
    data = json.loads((ROOT / "aura" / "integrations.json").read_text(encoding="utf-8"))
    assert data["schema_version"] == 1
    assert any(entry["id"] == "blender" for entry in data["apps"])


def test_cli_lists_and_filters_integrations(capsys):
    assert main(["list", "--category", "ai-coding-agents"]) == 0
    output = capsys.readouterr().out
    assert "claude" in output
    assert "blender" not in output


def test_cli_shows_limits_and_status(capsys):
    assert main(["show", "blender"]) == 0
    output = capsys.readouterr().out
    assert "external-tool-only" in output
    assert "No Aura bpy bridge" in output


def test_cli_unknown_integration_returns_error(capsys):
    assert main(["show", "made-up-app"]) == 2
    assert "Unknown integration" in capsys.readouterr().err


def test_all_academy_examples_execute():
    examples = sorted((ROOT / "examples" / "academy").glob("*.aura"))
    assert len(examples) >= 12
    for example in examples:
        output = []
        source = example.read_text(encoding="utf-8")
        Interpreter(output=output.append).run(source)
        assert output, f"{example.name} did not produce output"


def test_cli_reports_vscode_extension_capabilities(capsys):
    assert main(["show", "vscode"]) == 0
    output = capsys.readouterr().out
    assert "workspace-extension" in output
    assert "No language server" in output


def test_doctor_checks_the_packaged_integration_registry(capsys):
    from aura import main as aura_main

    assert aura_main(["doctor"]) == 0
    assert "Integration registry: OK" in capsys.readouterr().out


def test_apps_json_output_is_parseable(capsys):
    assert main(["list", "--search", "blender", "--json"]) == 0
    data = json.loads(capsys.readouterr().out)
    assert any(entry["id"] == "blender" for entry in data)
    assert main(["categories", "--json"]) == 0
    categories = json.loads(capsys.readouterr().out)
    assert categories["games"] >= 100
    assert categories["education-and-learning"] >= 15


def test_apps_kind_filter(capsys):
    assert main(["list", "--kind", "ai-agent"]) == 0
    output = capsys.readouterr().out
    assert "claude" in output
    assert "blender" not in output


def test_registry_schema_and_machine_readable_metadata():
    plugin_schema = json.loads((ROOT / "schemas/aura-plugin.schema.json").read_text(encoding="utf-8"))
    connector_schema = json.loads((ROOT / "schemas/aura-connector.schema.json").read_text(encoding="utf-8"))
    assert plugin_schema["properties"]["kind"]["const"] == "aura-plugin"
    assert connector_schema["properties"]["kind"]["const"] == "aura-connector"
    assert "permissions" in plugin_schema["required"]
    assert "endpoints" in connector_schema["required"]
