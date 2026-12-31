"""Scaffold and validate Aura plugin and connector manifests.

This module never imports or executes third-party code. Validation is metadata-only.
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path, PurePosixPath, PureWindowsPath
import sys
from typing import Any

PLUGIN_PERMISSIONS = {
    "project.read", "project.write", "network.request",
    "process.spawn", "app.launch", "secrets.access",
}
CONNECTOR_PERMISSIONS = {"network.request", "secrets.access", "project.read", "project.write"}
ID_PATTERN = re.compile(r"^[a-z0-9][a-z0-9._-]{2,79}$")
VERSION_PATTERN = re.compile(r"^\d+\.\d+\.\d+(?:[-+][0-9A-Za-z.-]+)?$")
SECRET_KEYS = {
    "token", "access_token", "refresh_token", "password", "client_secret",
    "api_key", "api_key_value", "private_key", "secret_value",
}


def _is_string_list(value: Any) -> bool:
    return isinstance(value, list) and all(isinstance(item, str) and item for item in value)


def _is_host_list(value: Any) -> bool:
    return _is_string_list(value) and all(
        re.fullmatch(r"[A-Za-z0-9.-]+(?::[0-9]{1,5})?", host)
        and not host.startswith(".") and not host.endswith(".")
        and ".." not in host
        for host in value
    )


def _check_common(data: dict[str, Any], kind: str) -> list[str]:
    errors: list[str] = []
    expected = f"aura-{kind}"
    if data.get("schema_version") != 1:
        errors.append("schema_version must be 1")
    if data.get("kind") != expected:
        errors.append(f"kind must be '{expected}'")
    for key in ("id", "name", "version", "api_version", "description"):
        if not isinstance(data.get(key), str) or not data[key].strip():
            errors.append(f"{key} must be a non-empty string")
    if isinstance(data.get("id"), str) and not ID_PATTERN.fullmatch(data["id"]):
        errors.append("id must be 3-80 lowercase letters, numbers, dots, underscores, or hyphens")
    if isinstance(data.get("version"), str) and not VERSION_PATTERN.fullmatch(data["version"]):
        errors.append("version must use semantic version format, for example 0.1.0")
    return errors


def _find_secret_fields(value: Any, prefix: str = "") -> list[str]:
    found: list[str] = []
    if isinstance(value, dict):
        for key, child in value.items():
            path = f"{prefix}.{key}" if prefix else key
            if key.casefold() in SECRET_KEYS:
                found.append(path)
            found.extend(_find_secret_fields(child, path))
    elif isinstance(value, list):
        for index, child in enumerate(value):
            found.extend(_find_secret_fields(child, f"{prefix}[{index}]"))
    return found


def validate_manifest(path: str | Path, kind: str) -> list[str]:
    """Return validation errors for a plugin or connector manifest."""
    file_path = Path(path)
    try:
        data = json.loads(file_path.read_text(encoding="utf-8"))
    except OSError as exc:
        return [f"Cannot read manifest: {exc}"]
    except json.JSONDecodeError as exc:
        return [f"Invalid JSON at line {exc.lineno}, column {exc.colno}: {exc.msg}"]
    if not isinstance(data, dict):
        return ["Manifest root must be a JSON object"]

    errors = _check_common(data, kind)
    for field in _find_secret_fields(data):
        errors.append(f"Do not store credentials in manifests: {field}")

    permissions = data.get("permissions", [])
    allowed = PLUGIN_PERMISSIONS if kind == "plugin" else CONNECTOR_PERMISSIONS
    if not _is_string_list(permissions):
        errors.append("permissions must be an array of non-empty strings")
    else:
        for permission in permissions:
            if permission not in allowed:
                errors.append(f"Unknown or disallowed permission: {permission}")

    if kind == "plugin":
        capabilities = data.get("capabilities", [])
        if not _is_string_list(capabilities):
            errors.append("capabilities must be an array of non-empty strings")
        entry_point = data.get("entry_point")
        if entry_point is not None and (
            not isinstance(entry_point, str) or not entry_point.strip()
            or Path(entry_point).is_absolute() or PureWindowsPath(entry_point).is_absolute()
            or ".." in PurePosixPath(entry_point).parts or ".." in PureWindowsPath(entry_point).parts
            or not entry_point.endswith(".aura")
        ):
            errors.append("entry_point must be a safe relative .aura path inside the plugin directory")
        dependencies = data.get("dependencies", [])
        if not _is_string_list(dependencies):
            errors.append("dependencies must be an array of non-empty strings")
        hosts = data.get("network_hosts", [])
        if not _is_host_list(hosts):
            errors.append("network_hosts must be an array of valid host names")
        elif hosts and "network.request" not in permissions:
            errors.append("network_hosts requires the network.request permission")
    else:
        provider = data.get("provider")
        if not isinstance(provider, str) or not provider.strip():
            errors.append("provider must be a non-empty string")
        auth = data.get("auth")
        if not isinstance(auth, dict):
            errors.append("auth must be an object describing host-managed authentication")
        else:
            auth_type = auth.get("type")
            if auth_type not in {"none", "host_managed", "oauth2", "api_key"}:
                errors.append("auth.type must be none, host_managed, oauth2, or api_key")
            elif auth_type != "none" and "secrets.access" not in permissions:
                errors.append("authenticated connectors must declare secrets.access for host-managed credentials")
            if "scopes" in auth and not _is_string_list(auth["scopes"]):
                errors.append("auth.scopes must be an array of non-empty strings")
        hosts = data.get("network_hosts", [])
        if not _is_host_list(hosts):
            errors.append("network_hosts must be an array of valid host names")
        elif hosts and "network.request" not in permissions:
            errors.append("network_hosts requires the network.request permission")
        endpoints = data.get("endpoints", [])
        if not isinstance(endpoints, list):
            errors.append("endpoints must be an array")
        else:
            endpoint_ids: set[str] = set()
            for index, endpoint in enumerate(endpoints):
                if not isinstance(endpoint, dict):
                    errors.append(f"endpoints[{index}] must be an object")
                    continue
                endpoint_id = endpoint.get("id")
                if not isinstance(endpoint_id, str) or not endpoint_id:
                    errors.append(f"endpoints[{index}].id must be a non-empty string")
                elif endpoint_id in endpoint_ids:
                    errors.append(f"duplicate endpoint id: {endpoint_id}")
                else:
                    endpoint_ids.add(endpoint_id)
                if not isinstance(endpoint.get("description"), str) or not endpoint["description"]:
                    errors.append(f"endpoints[{index}].description must be a non-empty string")
                if endpoint.get("method", "GET") not in {"GET", "POST", "PUT", "PATCH", "DELETE"}:
                    errors.append(f"endpoints[{index}].method is not supported")
                if not isinstance(endpoint.get("requires_confirmation", False), bool):
                    errors.append(f"endpoints[{index}].requires_confirmation must be boolean")
                if endpoint.get("method", "GET") in {"POST", "PUT", "PATCH", "DELETE"} and endpoint.get("requires_confirmation") is not True:
                    errors.append(f"endpoints[{index}] must require confirmation for write operations")
    return errors


def run_plugin(manifest_path: str | Path) -> int:
    """Execute a trusted Aura-only plugin entry point with the core interpreter."""
    manifest_file = Path(manifest_path).expanduser().resolve()
    errors = validate_manifest(manifest_file, "plugin")
    if errors:
        for error in errors:
            print(f"FAIL: {error}", file=sys.stderr)
        return 1
    data = json.loads(manifest_file.read_text(encoding="utf-8"))
    entry = data.get("entry_point")
    if not isinstance(entry, str) or not entry.endswith(".aura"):
        print("aura: plugin entry_point must reference an Aura .aura file", file=sys.stderr)
        return 1
    root = manifest_file.parent.resolve()
    entry_path = (root / entry).resolve()
    if root not in entry_path.parents or not entry_path.is_file():
        print("aura: plugin entry point must be an existing file inside the plugin directory", file=sys.stderr)
        return 1
    try:
        from . import Interpreter
        Interpreter().run_file(entry_path)
    except Exception as exc:
        print(f"aura: plugin failed: {exc}", file=sys.stderr)
        return 1
    return 0


def _template(kind: str, plugin_id: str, name: str) -> dict[str, Any]:
    base = {
        "schema_version": 1,
        "kind": f"aura-{kind}",
        "id": plugin_id,
        "name": name,
        "version": "0.1.0",
        "api_version": "1",
        "description": f"Starter {kind} manifest. No code is executed by Aura's validator.",
        "permissions": [],
    }
    if kind == "plugin":
        base.update({
            "capabilities": [],
            "entry_point": "plugin.aura",
            "dependencies": [],
            "network_hosts": [],
        })
    else:
        base.update({
            "provider": "example-provider",
            "auth": {"type": "none", "scopes": []},
            "network_hosts": [],
            "endpoints": [],
        })
    return base


def _run_init(kind: str, directory: str, plugin_id: str, name: str) -> int:
    if not ID_PATTERN.fullmatch(plugin_id):
        print("aura: ID must be 3-80 lowercase letters, numbers, dots, underscores, or hyphens", file=sys.stderr)
        return 2
    target_dir = Path(directory)
    try:
        target_dir.mkdir(parents=True, exist_ok=True)
    except OSError as exc:
        print(f"aura: cannot create directory: {exc}", file=sys.stderr)
        return 2
    filename = "aura-plugin.json" if kind == "plugin" else "aura-connector.json"
    target = target_dir / filename
    if target.exists():
        print(f"aura: refusing to overwrite existing manifest: {target}", file=sys.stderr)
        return 2
    target.write_text(json.dumps(_template(kind, plugin_id, name), indent=2) + "\n", encoding="utf-8")
    if kind == "plugin":
        (target_dir / "plugin.aura").write_text(
            '# Aura plugin entry point. Plugin source is Aura, not Python.\n'
            'fn run() {\n'
            '    print("Hello from an Aura plugin")\n'
            '}\n'
            'run()\n',
            encoding="utf-8",
        )
    print(f"Created {target}")
    print(f"Validate with: python -m aura {kind} validate {target}")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="aura extensions", description="Scaffold and validate plugin and connector manifests.")
    top = parser.add_subparsers(dest="kind", required=True)
    for kind in ("plugin", "connector"):
        group = top.add_parser(kind)
        commands = group.add_subparsers(dest="action", required=True)
        init = commands.add_parser("init", help=f"Create a starter {kind} manifest")
        init.add_argument("directory")
        init.add_argument("--id", required=True)
        init.add_argument("--name", required=True)
        validate = commands.add_parser("validate", help=f"Validate a {kind} manifest without executing code")
        validate.add_argument("manifest")
        if kind == "plugin":
            execute = commands.add_parser("run", help="Run a trusted Aura-only plugin entry point")
            execute.add_argument("manifest")
    args = parser.parse_args(argv)
    if args.action == "init":
        return _run_init(args.kind, args.directory, args.id, args.name)
    if args.kind == "plugin" and args.action == "run":
        return run_plugin(args.manifest)
    errors = validate_manifest(args.manifest, args.kind)
    if errors:
        for error in errors:
            print(f"FAIL: {error}", file=sys.stderr)
        return 1
    print(f"OK: {args.kind} manifest is structurally valid.")
    print("No plugin code or connector calls were executed.")
    return 0
