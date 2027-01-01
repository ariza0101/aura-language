import re

import pytest

from aura import AuraError, Interpreter, Lexer, main, run


def test_print_and_variables():
    output = []
    run('let name = "Aura"\nprint("Hello " + name)', output.append)
    assert output == ["Hello Aura"]


def test_arithmetic_precedence():
    output = []
    run("print(2 + 3 * 4)\nprint((2 + 3) * 4)", output.append)
    assert output == ["14", "20"]


def test_function_and_return():
    output = []
    run("fn square(x) { return x * x }\nprint(square(9))", output.append)
    assert output == ["81"]


def test_if_else_and_boolean_operators():
    output = []
    run('if 3 > 2 and true { print("yes") } else { print("no") }', output.append)
    run('if false or not false { print("also yes") }', output.append)
    assert output == ["yes", "also yes"]


def test_while_loop_and_assignment():
    output = []
    run("let n = 0\nwhile n < 3 {\n print(n)\n n = n + 1\n}", output.append)
    assert output == ["0", "1", "2"]


def test_builtin_range_and_len():
    output = []
    run('print(len(range(1, 5)))', output.append)
    assert output == ["4"]


def test_recursive_function():
    output = []
    run("fn factorial(n) {\n if n <= 1 { return 1 }\n return n * factorial(n - 1)\n}\nprint(factorial(5))", output.append)
    assert output == ["120"]


def test_closure_reads_outer_variable():
    output = []
    run("let base = 7\nfn add_base(x) { return base + x }\nprint(add_base(5))", output.append)
    assert output == ["12"]


def test_undefined_name_is_reported():
    with pytest.raises(AuraError, match="Undefined name"):
        run("print(missing)")


def test_wrong_argument_count_is_reported():
    with pytest.raises(AuraError, match="expects 1 argument"):
        run("fn one(x) { return x }\none()")


def test_comments_and_escaped_strings():
    output = []
    run('print("line\\nnext") # comment\n', output.append)
    assert output == ["line\nnext"]


def test_for_in_loop_over_range():
    output = []
    run("for value in range(1, 4) { print(value) }", output.append)
    assert output == ["1", "2", "3"]


def test_for_in_loop_over_string():
    output = []
    run('for letter in "Aura" { print(letter) }', output.append)
    assert output == ["A", "u", "r", "a"]


def test_break_and_continue():
    output = []
    source = """
let n = 0
while n < 6 {
    n = n + 1
    if n == 2 { continue }
    if n == 5 { break }
    print(n)
}
"""
    run(source, output.append)
    assert output == ["1", "3", "4"]


def test_semicolon_separates_statements():
    output = []
    run('let x = 2; let y = 3; print(x + y)', output.append)
    assert output == ["5"]


@pytest.mark.parametrize("source, message", [
    ("return 1", "return can only be used inside a function"),
    ("break", "break can only be used inside a loop"),
    ("continue", "continue can only be used inside a loop"),
])
def test_loop_control_and_return_are_rejected_outside_valid_context(source, message):
    with pytest.raises(AuraError) as exc:
        run(source)
    assert message in str(exc.value)


def test_for_in_rejects_non_iterable_values():
    with pytest.raises(AuraError, match="requires an iterable"):
        run("for item in 42 { print(item) }")


def test_multiline_if_else_keeps_block_separators():
    output = []
    source = """
fn classify(value) {
    if value > 0 {
        return "positive"
    } else {
        return "not positive"
    }
}
print(classify(3))
print(classify(0))
"""
    run(source, output.append)
    assert output == ["positive", "not positive"]


def test_for_loop_continue_and_break():
    output = []
    run("""
for value in range(0, 8) {
    if value == 2 { continue }
    if value == 5 { break }
    print(value)
}
""", output.append)
    assert output == ["0", "1", "3", "4"]


def test_loop_control_cannot_escape_a_function():
    with pytest.raises(AuraError, match="same function"):
        run("""
fn stop() { break }
let n = 0
while n < 2 {
    stop()
    n = n + 1
}
""")


def test_nested_loop_break_only_exits_inner_loop():
    output = []
    run("""
for outer in range(1, 3) {
    for inner in range(1, 4) {
        if inner == 2 { break }
        print(outer * 10 + inner)
    }
}
""", output.append)
    assert output == ["11", "21"]


def test_for_loop_variable_does_not_leak():
    with pytest.raises(AuraError, match="Undefined name"):
        run('for item in "a" { print(item) }\nprint(item)')


def test_boolean_operators_short_circuit():
    output = []
    run("""
fn emit() { print("called"); return true }
let a = false and emit()
let b = true or emit()
""", output.append)
    assert output == []


def test_builtin_input_and_type_conversion():
    interpreter = Interpreter(output=lambda _: None, input_fn=lambda prompt: "42")
    result = interpreter.run('let answer = int(input("Number: "))\nprint(type(answer))')
    assert result is None


def test_lexer_reports_unexpected_character_location():
    with pytest.raises(AuraError, match=r"\[2:1\] Unexpected character"):
        Lexer("let x = 1\n@").scan()


def test_lexer_rejects_unterminated_string():
    with pytest.raises(AuraError, match="Unterminated string"):
        Lexer('print("unfinished)').scan()


def test_runtime_reports_division_by_zero():
    with pytest.raises(AuraError, match="Invalid operation '/'"):
        run("print(10 / 0)")


def test_runtime_reports_invalid_operand_types():
    with pytest.raises(AuraError, match="Invalid operation"):
        run('print("hello" - 2)')


def test_duplicate_function_parameters_are_rejected():
    with pytest.raises(AuraError, match="Duplicate function parameter"):
        run("fn bad(x, x) { return x }")


def test_repl_interpreter_keeps_state_between_runs():
    interpreter = Interpreter(output=lambda _: None)
    interpreter.run("let value = 40")
    assert interpreter.run("value + 2") == 42


def test_cli_help(capsys):
    assert main(["--help"]) == 0
    help_output = capsys.readouterr().out
    assert "Usage:" in help_output
    assert "aura agent install" in help_output


def test_cli_missing_file_returns_error(capsys):
    assert main(["this-file-does-not-exist.aura"]) == 2
    assert "aura:" in capsys.readouterr().err


def test_cli_runs_example_file(capsys):
    assert main(["examples/hello.aura"]) == 0
    output = capsys.readouterr().out
    assert "Hello from Aura!" in output
    assert "9 squared is 81" in output


def test_array_literal_and_indexing():
    output = []
    run("let items = [10, 20, 30]\nprint(items[0])\nprint(items[2])", output.append)
    assert output == ["10", "30"]


def test_array_can_contain_expressions_and_nested_arrays():
    output = []
    run("let items = [2 + 3, [7, 8]]\nprint(items[0])\nprint(items[1][1])", output.append)
    assert output == ["5", "8"]


def test_map_literal_and_string_key_indexing():
    output = []
    run('let player = {"name": "Ari", "score": 12}\nprint(player["name"])\nprint(player["score"])', output.append)
    assert output == ["Ari", "12"]


def test_map_accepts_expression_keys_and_values():
    output = []
    run('let key = "level"\nlet data = {key: 2 + 3}\nprint(data[key])', output.append)
    assert output == ["5"]


def test_collection_builtins_append_pop_keys_values_and_has():
    output = []
    run('''
let items = [1, 2]
append(items, 3)
print(len(items))
print(pop(items))
print(has(items, 1))
let data = {"x": 4, "y": 5}
print(len(keys(data)))
print(len(values(data)))
print(has(data, "x"))
''', output.append)
    assert output == ["3", "3", "true", "2", "2", "true"]


def test_string_indexing():
    output = []
    run('print("Aura"[1])', output.append)
    assert output == ["u"]


@pytest.mark.parametrize("source", [
    "print([1, 2][9])",
    'print({"x": 1}["missing"])',
])
def test_invalid_collection_index_is_reported(source):
    with pytest.raises(AuraError, match="Invalid index"):
        run(source)


def test_indexing_non_indexable_value_is_reported():
    with pytest.raises(AuraError, match="Invalid index"):
        run("print(42[0])")


def test_collection_builtins_validate_arguments():
    with pytest.raises(AuraError, match=r"append\(\) expects an array"):
        run("append(4, 5)")
    with pytest.raises(AuraError, match=r"keys\(\) expects a map"):
        run("keys([1, 2])")


def test_map_duplicate_key_uses_last_value():
    output = []
    run('let data = {"x": 1, "x": 2}\nprint(data["x"])', output.append)
    assert output == ["2"]


def test_type_reports_aura_collection_names():
    output = []
    run('print(type([]))\nprint(type({}))', output.append)
    assert output == ["array", "map"]


def test_empty_array_and_map_literals():
    output = []
    run('let items = []\nlet data = {}\nprint(len(items))\nprint(len(data))', output.append)
    assert output == ["0", "0"]


def test_map_with_numeric_keys():
    output = []
    run('let scores = {1: "one", 2: "two"}\nprint(scores[2])', output.append)
    assert output == ["two"]


def test_print_and_str_use_aura_value_formatting():
    output = []
    run('print(true, false, nil)\nprint(str([true, 2]))', output.append)
    assert output == ["true false nil", "[true, 2]"]


def test_array_index_assignment():
    output = []
    run("let items = [1, 2, 3]\nitems[1] = 9\nprint(items[1])", output.append)
    assert output == ["9"]


def test_map_index_assignment_can_add_and_replace_keys():
    output = []
    run('let data = {"x": 1}\ndata["x"] = 2\ndata["y"] = 3\nprint(data["x"] + data["y"])', output.append)
    assert output == ["5"]


def test_nested_index_assignment():
    output = []
    run("let items = [[1, 2], [3, 4]]\nitems[1][0] = 8\nprint(items[1][0])", output.append)
    assert output == ["8"]


def test_index_assignment_rejects_immutable_targets():
    with pytest.raises(AuraError, match="Invalid indexed assignment"):
        run('let value = "Aura"\nvalue[0] = "O"')


def test_index_assignment_reports_out_of_range():
    with pytest.raises(AuraError, match="Invalid indexed assignment"):
        run("let items = [1]\nitems[4] = 9")


def test_cli_doctor_checks_runtime_and_collections(capsys):
    assert main(["doctor"]) == 0
    output = capsys.readouterr().out
    assert "Aura doctor: OK" in output
    assert "Arrays, maps, and indexed assignment: OK" in output


def test_cli_version(capsys):
    assert main(["--version"]) == 0
    assert "Aura 0.1.0" in capsys.readouterr().out


def test_game_inventory_example_runs(capsys):
    assert main(["examples/game_inventory.aura"]) == 0
    output = capsys.readouterr().out
    assert "Added item count: 3" in output
    assert "potion type: consumable" in output
    assert "torch type: unregistered" in output


def test_media_timeline_example_runs(capsys):
    assert main(["examples/media_timeline.aura"]) == 0
    output = capsys.readouterr().out
    assert "Project: Aura Demo Reel" in output
    assert "Timeline seconds: 19" in output


def test_multiline_array_and_nested_map_literals():
    output = []
    run('''
let clips = [
    {"name": "intro", "meta": {"fps": 30}},
    {"name": "outro", "meta": {"fps": 60}},
]
print(clips[0]["name"])
print(clips[1]["meta"]["fps"])
''', output.append)
    assert output == ["intro", "60"]



def test_array_slicing_with_start_end_and_step():
    output = []
    run("""
let items = [0, 1, 2, 3, 4, 5]
print(items[1:4])
print(items[:3])
print(items[3:])
print(items[::2])
print(items[1:5:2])
""", output.append)
    assert output == ["[1, 2, 3]", "[0, 1, 2]", "[3, 4, 5]", "[0, 2, 4]", "[1, 3]"]


def test_array_slicing_supports_negative_bounds_and_reverse():
    output = []
    run("""
let items = [0, 1, 2, 3, 4]
print(items[-3:-1])
print(items[::-1])
""", output.append)
    assert output == ["[2, 3]", "[4, 3, 2, 1, 0]"]


def test_string_slicing():
    output = []
    run('print("AuraLanguage"[4:])\nprint("abcdef"[::2])', output.append)
    assert output == ["Language", "ace"]


def test_slice_bounds_must_be_integers():
    with pytest.raises(AuraError, match="Slice indexes must be integers"):
        run('let items = [1, 2, 3]\nprint(items["1":])')


def test_slice_step_cannot_be_zero():
    with pytest.raises(AuraError, match="Invalid slice"):
        run("let items = [1, 2, 3]\nprint(items[::0])")


def test_only_arrays_and_strings_can_be_sliced():
    with pytest.raises(AuraError, match="Slicing expects an array or string"):
        run('let data = {"x": 1}\nprint(data[0:1])')


def test_empty_index_is_rejected():
    with pytest.raises(AuraError, match="Empty index"):
        run("let items = [1, 2]\nprint(items[])")


def test_slicing_example_runs(capsys):
    assert main(["examples/slicing.aura"]) == 0
    output = capsys.readouterr().out.splitlines()
    assert output == [
        "[gameplay, outro]",
        "[intro, gameplay]",
        "[outro, credits]",
        "[credits, outro, gameplay, intro]",
        "Language",
        "ArLnug",
    ]


def test_slice_returns_independent_array():
    output = []
    run("""
let original = [1, 2, 3]
let copied = original[1:]
copied[0] = 99
print(original[1])
print(copied[0])
""", output.append)
    assert output == ["2", "99"]


def test_slice_rejects_boolean_bounds():
    with pytest.raises(AuraError, match="Slice indexes must be integers"):
        run("let items = [1, 2, 3]\nprint(items[true:])")



def test_map_identifier_keys_are_string_shorthand_and_variables_still_work():
    output = []
    run("""
let dynamic_key = "runtime"
let data = {name: "Aura", version: 1, dynamic_key: "value"}
print(data["name"])
print(data["runtime"])
""", output.append)
    assert output == ["Aura", "value"]


@pytest.mark.parametrize("source, expected", [
    ("print(1e3)", "1000.0"),
    ("print(1.25e2)", "125.0"),
    ("print(2E-2)", "0.02"),
    ("print(3e+1)", "30.0"),
])
def test_scientific_notation_numeric_literals(source, expected):
    output = []
    run(source, output.append)
    assert output == [expected]


@pytest.mark.parametrize("source", ["1e", "1e+", "2.5E-"])
def test_scientific_notation_requires_exponent_digits(source):
    with pytest.raises(AuraError, match="Expected digits in numeric exponent"):
        Lexer(source).scan()


def test_string_standard_library_operations():
    output = []
    run("""
let phrase = "  Aura Language  "
print(upper(phrase))
print(lower("AURA"))
print(trim(phrase))
print(split("red,green,blue", ","))
print(join("-", ["a", "b", "c"]))
print(replace("aura aura", "aura", "AI"))
print(starts_with("AuraLang", "Aura"))
print(ends_with("AuraLang", "Lang"))
print(contains("AuraLang", "raL"))
""", output.append)
    assert output == [
        "  AURA LANGUAGE  ", "aura", "Aura Language",
        "[red, green, blue]", "a-b-c", "AI AI", "true", "true", "true",
    ]


@pytest.mark.parametrize("source, message", [
    ('upper(42)', "upper() expects a string"),
    ('split("a", 2)', "split() expects a string"),
    ('join(",", [1, 2])', "join() array items must all be strings"),
    ('replace("a", "a", 1)', "replace() expects three strings"),
    ('starts_with("a", 1)', "starts_with() expects two strings"),
])
def test_string_standard_library_validates_arguments(source, message):
    with pytest.raises(AuraError, match=re.escape(message)):
        run(source)


def test_assert_builtin_accepts_true_conditions_and_returns_nil():
    output = []
    run('print(assert(2 + 2 == 4))', output.append)
    assert output == ["nil"]


@pytest.mark.parametrize("source, message", [
    ("assert(false)", "Assertion failed"),
    ('assert(2 + 2 == 5, "math mismatch")', "math mismatch"),
    ("assert(0)", "Assertion failed"),
])
def test_assert_builtin_reports_failed_conditions(source, message):
    with pytest.raises(AuraError, match=re.escape(message)):
        run(source)


def test_assert_builtin_uses_aura_truthiness_for_empty_collections():
    run("assert([])\nassert({})")

def test_assertions_example_runs(capsys):
    assert main(["examples/assertions.aura"]) == 0
    assert "All checks passed" in capsys.readouterr().out

def test_numeric_rounding_builtins():
    output = []
    run("""
print(floor(3.9))
print(floor(-3.1))
print(ceil(3.1))
print(ceil(-3.9))
print(round(3.14159, 2))
print(round(2.5))
""", output.append)
    assert output == ["3", "-4", "4", "-3", "3.14", "2"]


@pytest.mark.parametrize("source, message", [
    ("floor(true)", "floor() expects a number"),
    ('ceil("4")', "ceil() expects a number"),
    ("round(1.2, 1.5)", "round() digits must be an integer"),
    ("round(false)", "round() expects a number"),
])
def test_numeric_rounding_builtins_validate_arguments(source, message):
    with pytest.raises(AuraError, match=re.escape(message)):
        run(source)


def test_array_aggregation_builtins():
    output = []
    run("""
print(sum([1, 2, 3.5]))
print(all([true, 1, "yes"]))
print(all([]))
print(any([false, 0, "ready"]))
print(any([]))
""", output.append)
    assert output == ["6.5", "true", "true", "true", "false"]


@pytest.mark.parametrize("source, message", [
    ("sum(4)", "sum() expects an array of numbers"),
    ("sum([1, true])", "sum() array items must all be numbers"),
    ("all(1)", "all() expects an array"),
    ("any(\"x\")", "any() expects an array"),
])
def test_array_aggregation_builtins_validate_arguments(source, message):
    with pytest.raises(AuraError, match=re.escape(message)):
        run(source)


def test_delete_builtin_removes_existing_map_key_and_reports_result():
    output = []
    run("""
let player = {name: "Ari", score: 12}
print(delete(player, "score"))
print(has(player, "score"))
print(delete(player, "missing"))
print(len(player))
""", output.append)
    assert output == ["true", "false", "false", "1"]


@pytest.mark.parametrize("source, message", [
    ("delete([], 0)", "delete() expects a map"),
    ('delete({"x": 1}, [])', "delete() map key must be hashable"),
])
def test_delete_builtin_validates_map_and_key(source, message):
    with pytest.raises(AuraError, match=re.escape(message)):
        run(source)


def test_map_filter_and_reduce_work_with_aura_callbacks():
    output = []
    run("""
fn double(value) { return value * 2 }
fn is_even(value) { return value % 2 == 0 }
fn add(total, value) { return total + value }
let numbers = [1, 2, 3, 4]
print(map(numbers, double))
print(filter(numbers, is_even))
print(reduce(numbers, 0, add))
""", output.append)
    assert output == ["[2, 4, 6, 8]", "[2, 4]", "10"]


def test_functional_collection_builtins_handle_empty_arrays():
    output = []
    run("""
fn double(value) { return value * 2 }
fn keep(value) { return true }
fn add(total, value) { return total + value }
print(map([], double))
print(filter([], keep))
print(reduce([], 17, add))
""", output.append)
    assert output == ["[]", "[]", "17"]


@pytest.mark.parametrize("source, message", [
    ("map(1, 2)", "map() expects an array"),
    ("filter({}, 2)", "filter() expects an array"),
    ("reduce(1, 0, 2)", "reduce() expects an array"),
    ("map([1], 2)", "expects a function callback"),
])
def test_functional_collection_builtins_validate_inputs(source, message):
    with pytest.raises(AuraError, match=re.escape(message)):
        run(source)


def test_functional_collection_callback_errors_are_aura_errors():
    with pytest.raises(AuraError, match="expects 2 argument"):
        run("fn pair(a, b) { return a + b }\nmap([1], pair)")


def test_try_catch_preserves_explicit_thrown_value():
    output = []
    run('try { throw "something went wrong" } catch problem { print(problem) }', output.append)
    assert output == ["something went wrong"]


def test_try_catch_converts_runtime_error_to_message_string():
    output = []
    run('try { print(missing_name) } catch problem { print(problem) }', output.append)
    assert output == ["Undefined name 'missing_name'"]


def test_try_catch_variable_is_scoped_to_catch_block():
    with pytest.raises(AuraError, match="Undefined name"):
        run('try { throw "temporary" } catch problem { print(problem) }\nprint(problem)')


def test_nested_try_catch_can_rethrow():
    output = []
    run('''
try {
    try {
        throw "inner"
    } catch inner_error {
        throw "outer"
    }
} catch outer_error {
    print(outer_error)
}
''', output.append)
    assert output == ["outer"]


def test_return_propagates_through_try_catch():
    output = []
    run('''
fn answer() {
    try {
        return 42
    } catch problem {
        return 0
    }
}
print(answer())
''', output.append)
    assert output == ["42"]


def test_loop_control_propagates_through_try_catch():
    output = []
    run('''
let count = 0
while true {
    try {
        break
    } catch problem {
        count = count + 1
    }
}
print(count)
''', output.append)
    assert output == ["0"]


def test_try_requires_catch_block():
    with pytest.raises(AuraError, match="Expected 'catch'"):
        run("try { print(1) }")


def test_throw_requires_a_value():
    with pytest.raises(AuraError, match="Expected an expression"):
        run("throw")


def test_uncaught_throw_becomes_a_clear_aura_runtime_error():
    with pytest.raises(AuraError, match="Uncaught throw: boom"):
        run('throw "boom"')


def test_try_catch_handles_throw_from_imported_module(tmp_path):
    module = tmp_path / "bad.aura"
    module.write_text('throw "module failed"\n', encoding="utf-8")
    main_file = tmp_path / "main.aura"
    main_file.write_text(
        'try { import "bad.aura" as bad } catch problem { print(problem) }\n',
        encoding="utf-8",
    )
    output = []
    Interpreter(output=output.append).run_file(main_file)
    assert output == ["module failed"]


def test_finally_runs_after_successful_try():
    output = []
    run('try { print("body") } finally { print("cleanup") }', output.append)
    assert output == ["body", "cleanup"]


def test_finally_runs_after_catch():
    output = []
    run('try { throw "problem" } catch error { print(error) } finally { print("cleanup") }', output.append)
    assert output == ["problem", "cleanup"]


def test_finally_runs_before_function_return_propagates():
    output = []
    run('''
fn value() {
    try {
        return 7
    } finally {
        print("cleanup")
    }
}
print(value())
''', output.append)
    assert output == ["cleanup", "7"]


def test_finally_runs_before_loop_break_propagates():
    output = []
    run('''
while true {
    try {
        break
    } finally {
        print("cleanup")
    }
}
''', output.append)
    assert output == ["cleanup"]


def test_finally_runs_before_uncaught_throw_propagates():
    output = []
    with pytest.raises(AuraError, match="Uncaught throw: problem"):
        run('try { throw "problem" } finally { print("cleanup") }', output.append)
    assert output == ["cleanup"]


def test_finally_error_overrides_pending_throw():
    with pytest.raises(AuraError, match="Uncaught throw: cleanup"):
        run('try { throw "original" } finally { throw "cleanup" }')


def test_finally_runs_before_uncaught_runtime_error_propagates():
    output = []
    with pytest.raises(AuraError, match="Undefined name"):
        run('try { print(missing_value) } finally { print("cleanup") }', output.append)
    assert output == ["cleanup"]


def test_try_requires_catch_or_finally():
    with pytest.raises(AuraError, match="Expected 'catch' or 'finally'"):
        run("try { print(1) }")


def test_elif_selects_first_matching_branch():
    output = []
    run('''
let score = 72
if score < 40 {
    print("low")
} elif score < 60 {
    print("medium")
} elif score < 80 {
    print("high")
} else {
    print("top")
}
''', output.append)
    assert output == ["high"]


def test_else_if_is_supported_as_an_elif_alias():
    output = []
    run('''
let value = 2
if value == 1 {
    print("one")
} else if value == 2 {
    print("two")
} else {
    print("other")
}
''', output.append)
    assert output == ["two"]


def test_elif_chain_can_continue_on_new_lines():
    output = []
    run('''
if false {
    print("first")
}
elif false {
    print("second")
}
elif true {
    print("third")
}
''', output.append)
    assert output == ["third"]


def test_if_without_matching_branch_or_else_runs_nothing():
    output = []
    run('if false { print("not run") } elif false { print("also not run") }', output.append)
    assert output == []


def test_match_case_selects_first_matching_case_and_wildcard():
    output = []
    run('''
let level = 2
match level {
    case 1 { print("easy") }
    case 2 { print("normal") }
    case _ { print("other") }
}
''', output.append)
    assert output == ["normal"]


def test_match_case_supports_string_and_boolean_patterns():
    output = []
    run('''
match "ready" {
    case "waiting" { print("wait") }
    case "ready" { print("go") }
}
match true {
    case false { print("off") }
    case true { print("on") }
}
''', output.append)
    assert output == ["go", "on"]


def test_match_case_supports_expression_patterns():
    output = []
    run('''
let expected = 4
match 2 + 2 {
    case expected { print("matched") }
    case _ { print("not matched") }
}
''', output.append)
    assert output == ["matched"]


def test_match_case_without_match_runs_no_case():
    output = []
    run('match 3 { case 1 { print("one") } case 2 { print("two") } }', output.append)
    assert output == []


def test_match_expression_is_evaluated_once():
    output = []
    run('''
fn selected() {
    print("evaluated")
    return 2
}
match selected() {
    case 1 { print("one") }
    case 2 { print("two") }
}
''', output.append)
    assert output == ["evaluated", "two"]


def test_match_requires_at_least_one_case():
    with pytest.raises(AuraError, match="match requires at least one case"):
        run("match 1 {}")


def test_match_wildcard_must_be_last():
    with pytest.raises(AuraError, match="Wildcard case must be the final"):
        run('match 1 { case _ {} case 1 {} }')


def test_aura_error_exposes_stable_structured_runtime_diagnostic():
    with pytest.raises(AuraError) as exc:
        run("print(missing)")
    diagnostic = exc.value.to_dict()
    assert diagnostic == {
        "code": "AURA3000",
        "phase": "runtime",
        "message": "Undefined name 'missing'",
        "source": None,
        "line": None,
        "column": None,
    }


def test_lexer_error_exposes_structured_location_and_phase():
    with pytest.raises(AuraError) as exc:
        Lexer("let x = 1\n@").scan()
    diagnostic = exc.value.to_dict()
    assert diagnostic["code"] == "AURA1000"
    assert diagnostic["phase"] == "lexical"
    assert diagnostic["line"] == 2
    assert diagnostic["column"] == 1
    assert "Unexpected character" in diagnostic["message"]


def test_parser_error_exposes_structured_syntax_location():
    with pytest.raises(AuraError) as exc:
        run("let value =")
    diagnostic = exc.value.to_dict()
    assert diagnostic["code"] == "AURA2000"
    assert diagnostic["phase"] == "syntax"
    assert diagnostic["line"] == 1
    assert diagnostic["column"] == 12

 
def test_run_file_attaches_source_path_to_lexical_diagnostics(tmp_path):
    from aura import Interpreter

    source_file = tmp_path / "broken.aura"
    source_file.write_text("let value = 1\n@", encoding="utf-8")

    with pytest.raises(AuraError) as exc:
        Interpreter().run_file(source_file)

    diagnostic = exc.value.to_dict()
    assert diagnostic["code"] == "AURA1000"
    assert diagnostic["phase"] == "lexical"
    assert diagnostic["source"] == str(source_file.resolve())
    assert diagnostic["line"] == 2
    assert diagnostic["column"] == 1


def test_run_file_attaches_source_path_to_runtime_diagnostics(tmp_path):
    from aura import Interpreter

    source_file = tmp_path / "runtime-error.aura"
    source_file.write_text("print(missing_name)", encoding="utf-8")

    with pytest.raises(AuraError) as exc:
        Interpreter().run_file(source_file)

    diagnostic = exc.value.to_dict()
    assert diagnostic["code"] == "AURA3000"
    assert diagnostic["phase"] == "runtime"
    assert diagnostic["source"] == str(source_file.resolve())
    assert diagnostic["message"] == "Undefined name 'missing_name'"

def test_for_in_array_iteration_uses_snapshot_when_array_is_appended():
    output = []
    run("""
let items = [1, 2]
for item in items {
    print(item)
    append(items, 3)
}
print(items)
""", output.append)
    assert output == ["1", "2", "[1, 2, 3, 3]"]


def test_for_in_map_iteration_uses_snapshot_when_map_is_extended():
    output = []
    run("""
let data = {"first": 1, "second": 2}
for key in data {
    print(key)
    data[key + "_copy"] = data[key]
}
print(len(data))
""", output.append)
    assert output == ["first", "second", "4"]


def test_for_in_string_iteration_is_character_based():
    output = []
    run('for character in "Hi!" { print(character) }', output.append)
    assert output == ["H", "i", "!"]

def test_enumerate_returns_index_value_pairs_and_supports_start():
    output = []
    run('print(enumerate(["a", "b"], 3))', output.append)
    assert output == ["[[3, a], [4, b]]"]


def test_zip_stops_at_shortest_input():
    output = []
    run('print(zip([1, 2, 3], ["a", "b"]))', output.append)
    assert output == ["[[1, a], [2, b]]"]


def test_sorted_and_reversed_do_not_mutate_input():
    output = []
    run('''
let values = [3, 1, 2]
print(sorted(values))
print(reversed(values))
print(values)
''', output.append)
    assert output == ["[1, 2, 3]", "[2, 1, 3]", "[3, 1, 2]"]


def test_collection_builtins_validate_arguments():
    with pytest.raises(AuraError, match="enumerate\\(\\) start must be an integer"):
        run('enumerate([1], "zero")')
    with pytest.raises(AuraError, match="zip\\(\\) expects"):
        run('zip([1], 2)')
    with pytest.raises(AuraError, match="sorted\\(\\) expects an array"):
        run('sorted("abc")')
    with pytest.raises(AuraError, match="reversed\\(\\) expects"):
        run('reversed(42)')


def test_collection_builtins_work_in_vm_too():
    from aura.bytecode import run_source
    output = []
    run_source('print(enumerate(["x", "y"]))\nprint(sorted([3, 1, 2]))', output.append)
    assert output == ["[[0, x], [1, y]]", "[1, 2, 3]"]


def test_typed_let_declarations_are_parsed_and_checked():
    from aura.typecheck import check_types

    check_types('let count: number = 3\\nlet title: string = "Aura"\\nlet ready: bool = true')
    with pytest.raises(AuraError, match="declared as number but its value is string"):
        check_types('let count: number = "three"')


def test_typed_let_declarations_accept_any_and_infer_unannotated_values():
    from aura.typecheck import check_types

    check_types('let value: any = "dynamic"\\nlet inferred = 42')


def test_typed_let_declarations_reject_unknown_type_names():
    with pytest.raises(AuraError, match="Unknown type 'integer'"):
        run('let count: integer = 3')


def test_typed_let_declarations_execute_in_interpreter_and_vm():
    from aura.bytecode import run_source

    source = 'let count: number = 3\\nprint(count)'
    output = []
    run(source, output.append)
    assert output == ["3"]
    vm_output = []
    run_source(source, vm_output.append)
    assert vm_output == ["3"]
