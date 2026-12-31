"""Local-first Aura package tooling.

The initial package manager supports reproducible local path dependencies only.
It never executes package code and never downloads from the network.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import sys
from pathlib import Path

PACKAGE_ID = re.compile(r"^[a-z0-9][a-z0-9._-]{2,79}$")
VERSION = re.compile(r"^\d+\.\d+\.\d+(?:[-+][0-9A-Za-z.-]+)?$")


def _read(path: Path) -> tuple[dict | None, list[str]]:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except OSError as exc:
        return None, [f"Cannot read package manifest: {exc}"]
    except json.JSONDecodeError as exc:
        return None, [f"Invalid JSON at line {exc.lineno}, column {exc.colno}: {exc.msg}"]
    if not isinstance(value, dict):
        return None, ["Package manifest root must be an object"]
    return value, []


def validate_manifest(path: str | Path) -> list[str]:
    data, errors = _read(Path(path))
    if errors:
        return errors
    assert data is not None
    if data.get("schema_version") != 1:
        errors.append("schema_version must be 1")
    if data.get("kind") != "aura-package":
        errors.append("kind must be 'aura-package'")
    if not isinstance(data.get("id"), str) or not PACKAGE_ID.fullmatch(data["id"]):
        errors.append("id must be 3-80 lowercase letters, numbers, dots, underscores, or hyphens")
    if not isinstance(data.get("name"), str) or not data["name"].strip():
        errors.append("name must be a non-empty string")
    if not isinstance(data.get("version"), str) or not VERSION.fullmatch(data["version"]):
        errors.append("version must use semantic version format")
    if not isinstance(data.get("entry_point"), str) or not data["entry_point"].endswith(".aura"):
        errors.append("entry_point must be an Aura .aura file")
    dependencies = data.get("dependencies", {})
    if not isinstance(dependencies, dict):
        errors.append("dependencies must be an object mapping package IDs to relative paths")
    else:
        for package_id, relative in dependencies.items():
            if not isinstance(package_id, str) or not PACKAGE_ID.fullmatch(package_id):
                errors.append(f"invalid dependency id: {package_id}")
            if not isinstance(relative, str) or not relative.strip():
                errors.append(f"dependency {package_id} must have a non-empty relative path")
                continue
            candidate = Path(relative)
            if candidate.is_absolute() or ".." in candidate.parts:
                errors.append(f"dependency {package_id} must use a safe path inside the workspace")
    return errors


def _manifest(root: Path) -> tuple[dict, Path]:
    path = root / "aura-package.json"
    errors = validate_manifest(path)
    if errors:
        raise ValueError("; ".join(errors))
    data, _ = _read(path)
    assert data is not None
    entry = (root / data["entry_point"]).resolve()
    if root.resolve() not in entry.parents or not entry.is_file():
        raise ValueError("entry_point must be an existing file inside the package directory")
    return data, path


def _tree_digest(root: Path) -> str:
    """Hash package source files deterministically, without generated metadata."""
    digest = hashlib.sha256()
    ignored = {".git", ".aura", "__pycache__"}
    for path in sorted(root.rglob("*"), key=lambda item: item.relative_to(root).as_posix()):
        relative = path.relative_to(root)
        if relative.as_posix() == "aura.lock.json" or any(part in ignored for part in relative.parts):
            continue
        if path.is_symlink():
            raise ValueError(f"package source contains a symlink: {relative}")
        if path.is_file():
            digest.update(relative.as_posix().encode("utf-8"))
            digest.update(bytes([0]))
            digest.update(path.read_bytes())
            digest.update(bytes([0]))
    return digest.hexdigest()

def _resolve(
    root: Path, stack: tuple[Path, ...] = (), workspace_root: Path | None = None
) -> list[dict]:
    root = root.resolve()
    workspace_root = root if workspace_root is None else workspace_root.resolve()
    if workspace_root not in root.parents and root != workspace_root:
        raise ValueError("dependency path resolves outside the workspace")
    if root in stack:
        chain = " -> ".join(item.name for item in (*stack, root))
        raise ValueError(f"local package dependency cycle: {chain}")
    data, manifest_path = _manifest(root)
    record = {
        "id": data["id"],
        "version": data["version"],
        "manifest": str(manifest_path.relative_to(root)),
        "manifest_sha256": hashlib.sha256(manifest_path.read_bytes()).hexdigest(),
        "source_sha256": _tree_digest(root),
        "source": str(root.relative_to(workspace_root)),
    }
    records = [record]
    for package_id, relative in sorted(data.get("dependencies", {}).items()):
        dependency_root = (root / relative).resolve()
        if root not in dependency_root.parents:
            raise ValueError(f"dependency {package_id} resolves outside its package directory")
        if not dependency_root.is_dir():
            raise ValueError(f"dependency {package_id} directory does not exist: {relative}")
        dependency, _ = _manifest(dependency_root)
        if dependency["id"] != package_id:
            raise ValueError(f"dependency key {package_id} does not match package id {dependency['id']}")
        records.extend(_resolve(dependency_root, (*stack, root), workspace_root))
    return records


def lock_workspace(directory: str | Path = ".") -> Path:
    root = Path(directory).resolve()
    records = _resolve(root)
    unique: dict[tuple[str, str], dict] = {}
    for item in records:
        key = (item["id"], item["version"])
        if key in unique and (
            unique[key]["manifest_sha256"] != item["manifest_sha256"]
            or unique[key]["source_sha256"] != item["source_sha256"]
        ):
            raise ValueError(f"conflicting package contents for {item['id']} {item['version']}")
        unique[key] = item
    lock = {
        "lock_version": 1,
        "root": {"id": records[0]["id"], "version": records[0]["version"]},
        "packages": [unique[key] for key in sorted(unique)],
    }
    destination = root / "aura.lock.json"
    destination.write_text(json.dumps(lock, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return destination


def install_local(directory: str | Path = ".") -> int:
    root = Path(directory).resolve()
    records = _resolve(root)[1:]
    target_root = root / ".aura" / "packages"
    for item in records:
        source = (root / item["source"]).resolve()
        target = target_root / item["id"] / item["version"]
        if target.exists():
            shutil.rmtree(target)
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copytree(source, target, ignore=shutil.ignore_patterns(".git", "__pycache__", ".aura"))
    lock_workspace(root)
    print(f"Installed {len(records)} local package(s) into {target_root}")
    print("No package code was executed; remote dependencies are not supported.")
    return 0


def _init(directory: str, package_id: str, name: str) -> int:
    if not PACKAGE_ID.fullmatch(package_id):
        print("aura: invalid package id", file=sys.stderr)
        return 2
    root = Path(directory)
    root.mkdir(parents=True, exist_ok=True)
    manifest = root / "aura-package.json"
    if manifest.exists():
        print(f"aura: refusing to overwrite {manifest}", file=sys.stderr)
        return 2
    data = {
        "schema_version": 1, "kind": "aura-package", "id": package_id,
        "name": name, "version": "0.1.0", "entry_point": "main.aura",
        "dependencies": {},
    }
    manifest.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    (root / "main.aura").write_text('# Aura package entry point\nprint("Hello from Aura package")\n', encoding="utf-8")
    print(f"Created {manifest}")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="aura package", description="Manage local Aura packages without executing dependencies.")
    commands = parser.add_subparsers(dest="action", required=True)
    init = commands.add_parser("init", help="Create a package")
    init.add_argument("directory")
    init.add_argument("--id", required=True)
    init.add_argument("--name", required=True)
    validate = commands.add_parser("validate", help="Validate a package manifest")
    validate.add_argument("manifest", nargs="?", default="aura-package.json")
    lock = commands.add_parser("lock", help="Resolve local dependencies and write aura.lock.json")
    lock.add_argument("directory", nargs="?", default=".")
    install = commands.add_parser("install", help="Install local path dependencies")
    install.add_argument("directory", nargs="?", default=".")
    args = parser.parse_args(argv)
    if args.action == "init":
        return _init(args.directory, args.id, args.name)
    if args.action == "validate":
        errors = validate_manifest(args.manifest)
        if errors:
            for error in errors:
                print(f"FAIL: {error}", file=sys.stderr)
            return 1
        print("OK: Aura package manifest is valid.")
        return 0
    try:
        if args.action == "lock":
            print(f"Wrote {lock_workspace(args.directory)}")
            return 0
        return install_local(args.directory)
    except (OSError, ValueError) as exc:
        print(f"aura package: {exc}", file=sys.stderr)
        return 1
