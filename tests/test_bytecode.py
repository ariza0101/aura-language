import pytest

from aura import AuraError, run
from aura.bytecode import Bytecode, Instruction, compile_source, run_source


def test_vm_compiles_to_real_instructions_and_disassembles():
    code = compile_source("let answer = 6 * 7\nprint(answer)")
    assert any(item.op == "BINARY" for item in code.instructions)
    assert "BUILD_LIST" not in code.disassemble()
    assert "CALL 1" in code.disassemble()


@pytest.mark.parametrize("source", [
    "let total = 1 + 2 * 3\nprint(total)",
    "let values = [1, 2, 3]\nvalues[1] = 9\nprint(values)",
    'let data = {name: "Aura", score: 10}\nprint(data.name)',
    'let data = {name: "Aura"}\nlet name = "score"\ndata[name] = 8\nprint(data[name])',
    'print("abcdef"[1:5:2])',
    "print(0 and missing_name)\nprint(1 or missing_name)",
    "let n = 0\nwhile n < 4 { n = n + 1 }\nprint(n)",
    "let total = 0\nfor n in [1, 2, 3, 4] { total = total + n }\nprint(total)",
    "let n = 0\nwhile true { n = n + 1\nif n == 3 { break } }\nprint(n)",
    "let total = 0\nfor n in [1, 2, 3, 4] { if n == 2 { continue }\ntotal = total + n }\nprint(total)",
])
def test_vm_and_interpreter_match_for_supported_programs(source):
    vm_output = []
    interpreter_output = []
    run_source(source, output=vm_output.append)
    run(source, output=interpreter_output.append)
    assert vm_output == interpreter_output


def test_vm_returns_final_expression_result():
    assert run_source("let value = 40\nvalue + 2") == 42


def test_vm_verifier_rejects_invalid_jump_targets():
    malformed = Bytecode([Instruction("JUMP", 99), Instruction("HALT")])
    with pytest.raises(AuraError, match="Invalid bytecode jump target"):
        from aura.bytecode import VirtualMachine
        VirtualMachine.verify(malformed)


def test_vm_cli_executes_file(tmp_path, capsys):
    from aura import main
    source = tmp_path / "vm_test.aura"
    source.write_text('print("VM ready")', encoding="utf-8")
    assert main(["vm", str(source)]) == 0
    assert capsys.readouterr().out.strip() == "VM ready"



def test_vm_supports_functions_recursion_and_closures():
    source = """
fn factorial(n) {
    if n <= 1 { return 1 }
    return n * factorial(n - 1)
}
fn make_adder(x) {
    fn add(y) { return x + y }
    return add
}
let add_ten = make_adder(10)
print(factorial(5))
print(add_ten(7))
"""
    vm_output = []
    interpreter_output = []
    run_source(source, output=vm_output.append)
    run(source, output=interpreter_output.append)
    assert vm_output == interpreter_output == ["120", "17"]


def test_vm_functions_work_with_map_filter_and_reduce():
    source = """
fn double(value) { return value * 2 }
fn even(value) { return value % 2 == 0 }
fn add(total, value) { return total + value }
let values = [1, 2, 3, 4]
print(map(values, double))
print(filter(values, even))
print(reduce(values, 0, add))
"""
    vm_output = []
    run_source(source, output=vm_output.append)
    assert vm_output == ["[2, 4, 6, 8]", "[2, 4]", "10"]


def test_vm_rejects_top_level_return():
    with pytest.raises(AuraError, match="return can only be used inside a function"):
        compile_source("return 1")


def test_vm_checks_function_arity():
    with pytest.raises(AuraError, match="expects 1 argument"):
        run_source("fn one(value) { return value }\none()")



def test_vm_matches_interpreter_for_imports(tmp_path):
    module = tmp_path / "values.aura"
    main = tmp_path / "main.aura"
    module.write_text("let answer = 42\n", encoding="utf-8")
    source = 'import "values.aura" as values\nprint(values.answer)\n'
    main.write_text(source, encoding="utf-8")
    vm_output = []
    interpreter_output = []
    run_source(source, output=vm_output.append, source_name=str(main))
    from aura import Interpreter
    Interpreter(output=interpreter_output.append).run_file(main)
    assert vm_output == interpreter_output == ["42"]


def test_vm_matches_interpreter_for_match_and_wildcard():
    source = """
let value = 2
match value {
    case 1 { print("one") }
    case 2 { print("two") }
    case _ { print("other") }
}
"""
    vm_output = []
    interpreter_output = []
    run_source(source, output=vm_output.append)
    run(source, output=interpreter_output.append)
    assert vm_output == interpreter_output == ["two"]


def test_vm_matches_interpreter_for_throw_catch_and_finally():
    source = """
try {
    throw "problem"
} catch error {
    print(error)
} finally {
    print("cleanup")
}
"""
    vm_output = []
    interpreter_output = []
    run_source(source, output=vm_output.append)
    run(source, output=interpreter_output.append)
    assert vm_output == interpreter_output == ["problem", "cleanup"]


def test_vm_catches_runtime_errors_and_runs_finally():
    source = """
try {
    missing_name
} catch error {
    print("caught")
} finally {
    print("finished")
}
"""
    vm_output = []
    interpreter_output = []
    run_source(source, output=vm_output.append)
    run(source, output=interpreter_output.append)
    assert vm_output == interpreter_output == ["caught", "finished"]
def test_vm_source_diagnostics_include_file_path_for_lexical_errors(tmp_path):
    from aura.bytecode import run_source

    source_file = tmp_path / "broken-vm.aura"
    with pytest.raises(AuraError) as exc:
        run_source("let value = 1\n@", source_name=str(source_file))

    diagnostic = exc.value.to_dict()
    assert diagnostic["code"] == "AURA1000"
    assert diagnostic["phase"] == "lexical"
    assert diagnostic["source"] == str(source_file.resolve())
    assert diagnostic["line"] == 2
    assert diagnostic["column"] == 1


def test_vm_source_diagnostics_include_file_path_for_runtime_errors(tmp_path):
    from aura.bytecode import run_source

    source_file = tmp_path / "runtime-vm.aura"
    with pytest.raises(AuraError) as exc:
        run_source("print(missing_name)", source_name=str(source_file))

    diagnostic = exc.value.to_dict()
    assert diagnostic["code"] == "AURA3000"
    assert diagnostic["phase"] == "runtime"
    assert diagnostic["source"] == str(source_file.resolve())
    assert diagnostic["message"] == "Undefined name 'missing_name'"


def test_vm_source_diagnostics_preserve_null_for_in_memory_sources():
    from aura.bytecode import run_source

    with pytest.raises(AuraError) as exc:
        run_source("print(missing_name)")

    assert exc.value.to_dict()["source"] is None
