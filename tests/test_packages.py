"""Tests for the local-first Aura package manager."""
import json
from pathlib import Path

from aura.packages import main, validate_manifest


def test_package_init_validate_and_refuse_overwrite(tmp_path, capsys):
    assert main(["init", str(tmp_path), "--id", "org.example.demo", "--name", "Demo"]) == 0
    manifest = tmp_path / "aura-package.json"
    assert validate_manifest(manifest) == []
    assert (tmp_path / "main.aura").is_file()
    assert main(["init", str(tmp_path), "--id", "org.example.demo", "--name", "Demo"]) == 2
    assert "refusing to overwrite" in capsys.readouterr().err


def test_package_rejects_traversal_and_invalid_dependencies(tmp_path):
    data = {
        "schema_version": 1, "kind": "aura-package", "id": "org.example.demo",
        "name": "Demo", "version": "0.1.0", "entry_point": "main.aura",
        "dependencies": {"org.example.dep": "../outside"},
    }
    manifest = tmp_path / "aura-package.json"
    manifest.write_text(json.dumps(data), encoding="utf-8")
    assert any("safe path inside the workspace" in error for error in validate_manifest(manifest))


def test_local_dependency_lock_and_install(tmp_path):
    assert main(["init", str(tmp_path), "--id", "org.example.root", "--name", "Root"]) == 0
    dep = tmp_path / "vendor" / "dep"
    assert main(["init", str(dep), "--id", "org.example.dep", "--name", "Dependency"]) == 0
    manifest = tmp_path / "aura-package.json"
    data = json.loads(manifest.read_text(encoding="utf-8"))
    data["dependencies"] = {"org.example.dep": "vendor/dep"}
    manifest.write_text(json.dumps(data), encoding="utf-8")

    assert main(["lock", str(tmp_path)]) == 0
    lock = json.loads((tmp_path / "aura.lock.json").read_text(encoding="utf-8"))
    assert [item["id"] for item in lock["packages"]] == ["org.example.dep", "org.example.root"]

    assert main(["install", str(tmp_path)]) == 0
    installed = tmp_path / ".aura" / "packages" / "org.example.dep" / "0.1.0"
    assert (installed / "aura-package.json").is_file()
    assert (installed / "main.aura").is_file()


def test_package_lock_rejects_missing_dependency(tmp_path, capsys):
    assert main(["init", str(tmp_path), "--id", "org.example.root", "--name", "Root"]) == 0
    manifest = tmp_path / "aura-package.json"
    data = json.loads(manifest.read_text(encoding="utf-8"))
    data["dependencies"] = {"org.example.missing": "vendor/missing"}
    manifest.write_text(json.dumps(data), encoding="utf-8")
    assert main(["lock", str(tmp_path)]) == 1
    assert "does not exist" in capsys.readouterr().err


def test_package_cli_is_dispatched_by_aura(tmp_path):
    from aura import main as aura_main
    assert aura_main(["package", "init", str(tmp_path), "--id", "org.example.cli", "--name", "CLI"]) == 0
    assert aura_main(["package", "validate", str(tmp_path / "aura-package.json")]) == 0


def test_package_lock_rejects_symlinked_dependency_escape(tmp_path):
    root = tmp_path / "workspace"
    dep_outside = tmp_path / "outside"
    root.mkdir()
    assert main(["init", str(root), "--id", "org.example.root", "--name", "Root"]) == 0
    assert main(["init", str(dep_outside), "--id", "org.example.dep", "--name", "Dependency"]) == 0
    (root / "vendor").mkdir()
    (root / "vendor" / "dep").symlink_to(dep_outside, target_is_directory=True)
    manifest = root / "aura-package.json"
    data = json.loads(manifest.read_text(encoding="utf-8"))
    data["dependencies"] = {"org.example.dep": "vendor/dep"}
    manifest.write_text(json.dumps(data), encoding="utf-8")
    assert main(["lock", str(root)]) == 1


def test_package_lock_tracks_source_tree_changes(tmp_path):
    assert main(["init", str(tmp_path), "--id", "org.example.hash", "--name", "Hash"]) == 0
    assert main(["lock", str(tmp_path)]) == 0
    lock_path = tmp_path / "aura.lock.json"
    first = json.loads(lock_path.read_text(encoding="utf-8"))["packages"][0]["source_sha256"]

    (tmp_path / "main.aura").write_text('print("changed")\n', encoding="utf-8")
    assert main(["lock", str(tmp_path)]) == 0
    second = json.loads(lock_path.read_text(encoding="utf-8"))["packages"][0]["source_sha256"]
    assert first != second


def test_package_lock_rejects_symlinked_source_file(tmp_path):
    assert main(["init", str(tmp_path), "--id", "org.example.symlink", "--name", "Symlink"]) == 0
    outside = tmp_path.parent / "outside.aura"
    outside.write_text('print("outside")\n', encoding="utf-8")
    (tmp_path / "linked.aura").symlink_to(outside)
    assert main(["lock", str(tmp_path)]) == 1

def test_package_lock_source_digest_is_stable_across_repeated_locks(tmp_path):
    assert main(["init", str(tmp_path), "--id", "org.example.stable", "--name", "Stable"]) == 0
    assert main(["lock", str(tmp_path)]) == 0
    lock_path = tmp_path / "aura.lock.json"
    first = json.loads(lock_path.read_text(encoding="utf-8"))["packages"][0]["source_sha256"]
    assert main(["lock", str(tmp_path)]) == 0
    second = json.loads(lock_path.read_text(encoding="utf-8"))["packages"][0]["source_sha256"]
    assert first == second
