import pytest

from aura import AuraError
from aura.typecheck import check_types


def test_function_literal_return_type_flows_into_call_site():
    check_types("""
fn answer() { return 42 }
let result = answer()
let doubled = result * 2
""")


def test_function_string_return_type_rejects_numeric_operation():
    with pytest.raises(AuraError, match="operator '\\+' cannot combine string and number"):
        check_types("""
fn greeting() { return "hello" }
let result = greeting() + 1
""")


def test_function_without_explicit_return_infers_nil():
    with pytest.raises(AuraError, match="requires numbers"):
        check_types("""
fn announce() { print("ready") }
let result = announce() - 1
""")


def test_matching_return_types_across_branches_are_inferred():
    check_types("""
fn choose(flag) {
    if flag { return 10 } else { return 20 }
}
let result = choose(true) + 1
""")


def test_mixed_branch_return_types_remain_dynamic():
    # The checker must not invent a single type for a union it cannot model.
    check_types("""
fn choose(flag) {
    if flag { return 10 } else { return "ten" }
}
let result = choose(true)
print(result)
""")


def test_nested_function_returns_do_not_pollute_outer_inference():
    with pytest.raises(AuraError, match="operator '\\+' cannot combine number and string"):
        check_types("""
fn outer() {
    fn inner() { return "nested" }
    return 5
}
let result = outer() + "!"
""")


def test_partial_return_branch_remains_dynamic():
    # A function may reach its end without returning, so the literal return
    # type is not a sound description of every call.
    check_types("""
fn maybe(flag) {
    if flag { return 42 }
}
let result = maybe(true)
result + " is not statically safe to reject"
""")


def test_nested_complete_return_branches_still_infer_precisely():
    with pytest.raises(AuraError, match="operator '\\+' cannot combine number and string"):
        check_types("""
fn choose(flag) {
    if flag {
        if flag { return 1 } else { return 2 }
    } else {
        return 3
    }
}
let result = choose(true) + "wrong"
""")


def test_exhaustive_match_with_returning_cases_infers_return_type():
    with pytest.raises(AuraError, match="operator '\\+' cannot combine number and string"):
        check_types("""
fn choose(flag) {
    match flag {
        case true { return 1 }
        case _ { return 2 }
    }
}
let result = choose(true) + "wrong"
""")


def test_non_exhaustive_match_does_not_infer_a_complete_return_type():
    check_types("""
fn maybe(flag) {
    match flag {
        case true { return 1 }
    }
}
let result = maybe(false)
result + " remains dynamic"
""")


def test_exhaustive_match_with_fallthrough_case_stays_dynamic():
    check_types("""
fn maybe(flag) {
    match flag {
        case true { return 1 }
        case _ { print("no value") }
    }
}
let result = maybe(true)
result + " remains dynamic"
""")
