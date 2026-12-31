import pytest

from aura import AuraError, run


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
