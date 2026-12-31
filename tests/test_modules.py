from pathlib import Path

import pytest

from aura import AuraError, Interpreter


def write(path: Path, source: str) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(source, encoding="utf-8")
    return path


def test_import_exposes_module_values_and_functions(tmp_path):
    write(tmp_path / "math_tools.aura", """
let answer = 42
fn add(a, b) { return a + b }
""")
    main = write(tmp_path / "main.aura", """
import "math_tools.aura" as tools
print(tools.answer)
print(tools.add(19, 23))
""")
    output = []
    Interpreter(output=output.append).run_file(main)
    assert output == ["42", "42"]


def test_import_is_relative_to_the_importing_module(tmp_path):
    write(tmp_path / "lib" / "numbers.aura", "let value = 21")
    write(tmp_path / "lib" / "nested" / "double.aura", """
import "../numbers.aura" as numbers
fn result() { return numbers.value * 2 }
""")
    main = write(tmp_path / "main.aura", """
import "lib/nested/double.aura" as double
print(double.result())
""")
    output = []
    Interpreter(output=output.append).run_file(main)
    assert output == ["42"]


def test_module_scope_is_isolated_from_importer(tmp_path):
    write(tmp_path / "module.aura", "let private_value = 9")
    main = write(tmp_path / "main.aura", """
import "module.aura" as module
print(module.private_value)
""")
    interpreter = Interpreter(output=lambda _: None)
    interpreter.run_file(main)
    with pytest.raises(AuraError, match="Undefined name"):
        interpreter.run("print(private_value)")


def test_module_is_cached_for_repeated_imports(tmp_path):
    write(tmp_path / "module.aura", "let value = 7")
    main = write(tmp_path / "main.aura", """
import "module.aura" as first
import "module.aura" as second
print(first.value + second.value)
""")
    output = []
    interpreter = Interpreter(output=output.append)
    interpreter.run_file(main)
    assert output == ["14"]
    assert len(interpreter.module_cache) == 1


def test_missing_module_has_clear_error(tmp_path):
    main = write(tmp_path / "main.aura", 'import "missing.aura" as missing')
    with pytest.raises(AuraError, match="Module file not found"):
        Interpreter().run_file(main)


def test_absolute_module_paths_are_rejected(tmp_path):
    module = write(tmp_path / "module.aura", "let value = 1")
    main = write(tmp_path / "main.aura", f'import "{module}" as module')
    with pytest.raises(AuraError, match="relative to the importing file"):
        Interpreter().run_file(main)


def test_module_import_requires_aura_extension(tmp_path):
    write(tmp_path / "module.txt", "let value = 1")
    main = write(tmp_path / "main.aura", 'import "module.txt" as module')
    with pytest.raises(AuraError, match="must end with .aura"):
        Interpreter().run_file(main)


def test_circular_import_is_reported(tmp_path):
    write(tmp_path / "a.aura", 'import "b.aura" as b')
    write(tmp_path / "b.aura", 'import "a.aura" as a')
    main = write(tmp_path / "main.aura", 'import "a.aura" as a')
    with pytest.raises(AuraError, match="Circular module import"):
        Interpreter().run_file(main)


def test_source_string_without_file_context_cannot_import():
    with pytest.raises(AuraError, match="requires running an Aura file"):
        Interpreter().run('import "module.aura" as module')


def test_missing_module_member_is_reported(tmp_path):
    write(tmp_path / "module.aura", "let value = 1")
    main = write(tmp_path / "main.aura", """
import "module.aura" as module
print(module.missing)
""")
    with pytest.raises(AuraError, match="has no member 'missing'"):
        Interpreter().run_file(main)


def test_import_does_not_export_builtin_names(tmp_path):
    write(tmp_path / "module.aura", "let value = 1")
    main = write(tmp_path / "main.aura", """
import "module.aura" as module
print(has(module, "print"))
""")
    output = []
    Interpreter(output=output.append).run_file(main)
    assert output == ["false"]
