"""Tests for safe Aura plugin and connector manifest tooling."""
import json
from pathlib import Path

from aura import main as aura_main
from aura.extensions import main, validate_manifest


ROOT = Path(__file__).resolve().parents[1]


def test_example_plugin_manifest_validates():
    path = ROOT / "examples/plugins/greeter/aura-plugin.json"
    assert validate_manifest(path, "plugin") == []


def test_example_connector_manifest_validates():
    path = ROOT / "examples/connectors/status/aura-connector.json"
    assert validate_manifest(path, "connector") == []


def test_plugin_init_creates_valid_manifest_and_refuses_overwrite(tmp_path, capsys):
    assert main(["plugin", "init", str(tmp_path), "--id", "org.example.demo", "--name", "Demo"]) == 0
    manifest = tmp_path / "aura-plugin.json"
    assert manifest.is_file()
    assert validate_manifest(manifest, "plugin") == []
    entry = tmp_path / "plugin.aura"
    assert entry.is_file()
    assert main(["plugin", "run", str(manifest)]) == 0
    assert main(["plugin", "init", str(tmp_path), "--id", "org.example.demo", "--name", "Demo"]) == 2
    assert "refusing to overwrite" in capsys.readouterr().err


def test_connector_init_creates_valid_manifest(tmp_path):
    assert main(["connector", "init", str(tmp_path), "--id", "org.example.api", "--name", "API"]) == 0
    manifest = tmp_path / "aura-connector.json"
    assert validate_manifest(manifest, "connector") == []
    data = json.loads(manifest.read_text(encoding="utf-8"))
    assert data["auth"]["type"] == "none"
    assert "secrets.access" not in data["permissions"]


def test_plugin_manifest_rejects_traversal_and_unknown_permissions(tmp_path):
    data = json.loads((ROOT / "examples/plugins/greeter/aura-plugin.json").read_text())
    data["entry_point"] = r"..\\outside.aura"
    data["permissions"] = ["system.root"]
    path = tmp_path / "bad-plugin.json"
    path.write_text(json.dumps(data))
    errors = validate_manifest(path, "plugin")
    assert any("safe relative .aura path" in error for error in errors)
    assert any("Unknown or disallowed permission" in error for error in errors)


def test_connector_manifest_rejects_embedded_secrets_and_unconfirmed_writes(tmp_path):
    data = json.loads((ROOT / "examples/connectors/status/aura-connector.json").read_text())
    data["api_key"] = "do-not-store-this"
    data["endpoints"].append({
        "id": "delete-data", "description": "Delete data",
        "method": "DELETE", "requires_confirmation": False
    })
    path = tmp_path / "bad-connector.json"
    path.write_text(json.dumps(data))
    errors = validate_manifest(path, "connector")
    assert any("Do not store credentials" in error for error in errors)
    assert any("must require confirmation" in error for error in errors)


def test_connector_requires_network_permission_for_hosts(tmp_path):
    data = json.loads((ROOT / "examples/connectors/status/aura-connector.json").read_text())
    data["permissions"] = ["secrets.access"]
    path = tmp_path / "missing-network-permission.json"
    path.write_text(json.dumps(data))
    assert any("network.request" in error for error in validate_manifest(path, "connector"))


def test_apps_search_and_categories(capsys):
    from aura.apps import main as apps_main
    assert apps_main(["list", "--search", "pixel art"]) == 0
    assert "Aseprite" in capsys.readouterr().out
    assert apps_main(["categories"]) == 0
    assert "3d-and-animation" in capsys.readouterr().out


def test_top_level_aura_cli_dispatches_plugin_and_connector_commands(tmp_path):
    plugin_dir = tmp_path / "plug"
    connector_dir = tmp_path / "connector"
    assert aura_main(["plugin", "init", str(plugin_dir), "--id", "org.example.plug", "--name", "Plug"]) == 0
    assert aura_main(["plugin", "validate", str(plugin_dir / "aura-plugin.json")]) == 0
    assert aura_main(["connector", "init", str(connector_dir), "--id", "org.example.conn", "--name", "Conn"]) == 0
    assert aura_main(["connector", "validate", str(connector_dir / "aura-connector.json")]) == 0


def test_manifest_rejects_invalid_semver_and_host_names(tmp_path):
    data = json.loads((ROOT / "examples/connectors/status/aura-connector.json").read_text())
    data["version"] = "not-a-version"
    data["network_hosts"] = ["https://evil.example/path"]
    path = tmp_path / "invalid.json"
    path.write_text(json.dumps(data))
    errors = validate_manifest(path, "connector")
    assert any("semantic version" in error for error in errors)
    assert any("valid host names" in error for error in errors)



def test_plugin_run_executes_aura_entrypoint(tmp_path, capsys):
    from aura.extensions import main as extensions_main

    plugin = tmp_path / "native-plugin"
    plugin.mkdir()
    manifest = {
        "schema_version": 1, "kind": "aura-plugin",
        "id": "org.example.native", "name": "Native Aura Plugin",
        "version": "0.1.0", "api_version": "1",
        "description": "Runnable Aura plugin.", "permissions": [],
        "capabilities": ["example.run"], "entry_point": "main.aura",
        "dependencies": [], "network_hosts": []
    }
    path = plugin / "aura-plugin.json"
    path.write_text(json.dumps(manifest), encoding="utf-8")
    (plugin / "main.aura").write_text('print("Aura plugin executed")', encoding="utf-8")
    assert extensions_main(["plugin", "run", str(path)]) == 0
    assert "Aura plugin executed" in capsys.readouterr().out


def test_plugin_run_rejects_python_entrypoint(tmp_path, capsys):
    plugin = tmp_path / "python-plugin"
    plugin.mkdir()
    manifest = {
        "schema_version": 1, "kind": "aura-plugin",
        "id": "org.example.python", "name": "Not Aura",
        "version": "0.1.0", "api_version": "1",
        "description": "Should be rejected.", "permissions": [],
        "capabilities": [], "entry_point": "plugin.py",
        "dependencies": [], "network_hosts": []
    }
    path = plugin / "aura-plugin.json"
    path.write_text(json.dumps(manifest), encoding="utf-8")
    assert main(["plugin", "run", str(path)]) == 1
    assert "safe relative .aura path" in capsys.readouterr().err



def test_builtin_aura_skillpacks_are_valid_and_cover_core_domains(capsys):
    from aura.skills import main as skills_main, load_skill

    assert skills_main(["list"]) == 0
    assert "45 Aura-native skill packs" in capsys.readouterr().out
    for skill_id in ("aura-language", "ai-agents", "plugin-development", "game-development",
                     "video-editing", "streaming", "three-dimensional", "web-development",
                     "mobile-development", "security", "testing", "robotics", "backend-development", "frontend-development", "api-engineering", "database-engineering", "cloud-architecture", "compiler-engineering", "systems-programming", "accessibility", "performance-engineering", "data-engineering", "machine-learning", "mathematics", "scientific-computing", "electronics", "embedded-systems", "cad-engineering", "architecture-design", "technical-writing", "research", "product-design", "localization", "quality-assurance", "creative-writing"):
        item = load_skill(skill_id)
        assert item["id"] == skill_id
        assert len(item["workflow"]) >= 5
        assert item["guardrails"]
    assert skills_main(["show", "plugin-development"]) == 0
    assert "Aura plugin development" in capsys.readouterr().out


def test_skill_cli_json_is_machine_readable(capsys):
    from aura.skills import main as skills_main

    assert skills_main(["show", "ai-agents", "--json"]) == 0
    data = json.loads(capsys.readouterr().out)
    assert data["id"] == "ai-agents"
    assert len(data["workflow"]) >= 5
