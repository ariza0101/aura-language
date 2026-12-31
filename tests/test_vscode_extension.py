"""Contract tests for the Aura VS Code language extension."""
import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
EXTENSION = ROOT / "editors" / "vscode-aura"


def _walk_patterns(value):
    if isinstance(value, dict):
        for key, child in value.items():
            if key in {"match", "begin", "end"} and isinstance(child, str):
                yield child
            else:
                yield from _walk_patterns(child)
    elif isinstance(value, list):
        for child in value:
            yield from _walk_patterns(child)


def test_vscode_extension_registers_aura_source_files():
    package = json.loads((EXTENSION / "package.json").read_text(encoding="utf-8"))
    language = package["contributes"]["languages"][0]
    assert language["id"] == "aura"
    assert ".aura" in language["extensions"]
    assert package["engines"]["vscode"]


def test_vscode_extension_grammar_is_valid_json_and_regex():
    grammar = json.loads((EXTENSION / "syntaxes/aura.tmLanguage.json").read_text(encoding="utf-8"))
    assert grammar["scopeName"] == "source.aura"
    patterns = list(_walk_patterns(grammar))
    assert patterns
    for pattern in patterns:
        re.compile(pattern)


def test_vscode_language_configuration_is_valid():
    config = json.loads((EXTENSION / "language-configuration.json").read_text(encoding="utf-8"))
    assert config["comments"]["lineComment"] == "#"
    assert ["{", "}"] in config["brackets"]
    assert ["[", "]"] in config["brackets"]
    assert ["(", ")"] in config["brackets"]


def test_vscode_extension_documents_its_actual_scope():
    readme = (EXTENSION / "README.md").read_text(encoding="utf-8")
    assert "TextMate-based VS Code extension" in readme
    assert "Not implemented" in readme
    assert (EXTENSION / ".vscode/launch.json").is_file()
