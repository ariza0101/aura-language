"""Conservative static type inference for Aura source.

The checker reports only contradictions proven from literals and local
bindings. Unknown values remain dynamic, preserving Aura's gradual evolution.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from . import AuraError, Lexer, Parser


@dataclass(frozen=True)
class TypeInfo:
    kind: str
    item: str = "unknown"


UNKNOWN = TypeInfo("unknown")
NUMBER = TypeInfo("number")
STRING = TypeInfo("string")
BOOL = TypeInfo("bool")
NIL = TypeInfo("nil")
FUNCTION = TypeInfo("function")
MAP = TypeInfo("map")


class StaticTypeChecker:
    """Infer simple value types and reject statically certain mismatches."""

    def __init__(self, source_name: str = "<source>"):
        self.source_name = source_name
        self.scopes: list[dict[str, TypeInfo]] = [{}]
        self.functions: dict[str, tuple[list[str], TypeInfo]] = {}
        self.return_types: list[list[TypeInfo]] = []

    def error(self, message: str) -> None:
        raise AuraError(
            f"{self.source_name}: {message}",
            code="AURA4001",
            phase="type",
            source=self.source_name,
        )

    def lookup(self, name: str) -> TypeInfo:
        for scope in reversed(self.scopes):
            if name in scope:
                return scope[name]
        return UNKNOWN

    def define(self, name: str, value: TypeInfo) -> None:
        self.scopes[-1][name] = value

    def assign(self, name: str, value: TypeInfo) -> None:
        for scope in reversed(self.scopes):
            if name in scope:
                previous = scope[name]
                if previous.kind != "unknown" and value.kind != "unknown" and previous.kind != value.kind:
                    self.error(f"cannot assign {value.kind} to '{name}' previously inferred as {previous.kind}")
                scope[name] = previous if previous.kind == "unknown" else value
                return
        self.error(f"cannot assign undefined name '{name}'")

    def compatible(self, left: TypeInfo, right: TypeInfo) -> bool:
        return left.kind == "unknown" or right.kind == "unknown" or left.kind == right.kind

    def expression(self, node: Any) -> TypeInfo:
        kind = node[0]
        if kind == "literal":
            value = node[1]
            if value is None:
                return NIL
            if isinstance(value, bool):
                return BOOL
            if isinstance(value, (int, float)):
                return NUMBER
            if isinstance(value, str):
                return STRING
            return UNKNOWN
        if kind == "name":
            return self.lookup(node[1])
        if kind == "list":
            item_types = [self.expression(item) for item in node[1]]
            known = {item.kind for item in item_types if item.kind != "unknown"}
            return TypeInfo("array", next(iter(known)) if len(known) == 1 else "unknown")
        if kind == "map":
            for key, value in node[1]:
                self.expression(key)
                self.expression(value)
            return MAP
        if kind == "index":
            collection = self.expression(node[1])
            index = self.expression(node[2])
            if collection.kind == "array":
                if index.kind not in ("number", "unknown"):
                    self.error(f"array index must be a number, got {index.kind}")
                return TypeInfo(collection.item)
            if collection.kind == "string":
                if index.kind not in ("number", "unknown"):
                    self.error(f"string index must be a number, got {index.kind}")
                return STRING
            if collection.kind == "map":
                return UNKNOWN
            if collection.kind != "unknown":
                self.error(f"cannot index a value of type {collection.kind}")
            return UNKNOWN
        if kind == "slice":
            collection = self.expression(node[1])
            for part in node[2:]:
                if part is not None:
                    value = self.expression(part)
                    if value.kind not in ("number", "unknown"):
                        self.error(f"slice indexes must be numbers, got {value.kind}")
            if collection.kind == "array":
                return collection
            if collection.kind == "string":
                return STRING
            if collection.kind != "unknown":
                self.error(f"cannot slice a value of type {collection.kind}")
            return UNKNOWN
        if kind == "member":
            self.expression(node[1])
            return UNKNOWN
        if kind == "unary":
            value = self.expression(node[2])
            if node[1] == "-" and value.kind not in ("number", "unknown"):
                self.error(f"unary '-' requires a number, got {value.kind}")
            return NUMBER if node[1] == "-" else BOOL
        if kind == "binary":
            op, left_node, right_node = node[1:]
            left, right = self.expression(left_node), self.expression(right_node)
            if op in ("and", "or", "==", "!="):
                return BOOL
            if op in ("<", "<=", ">", ">="):
                if not self.compatible(left, right) or left.kind not in ("number", "string", "unknown"):
                    self.error(f"operator '{op}' cannot compare {left.kind} and {right.kind}")
                return BOOL
            if op == "+":
                if not self.compatible(left, right) or left.kind not in ("number", "string", "array", "unknown"):
                    self.error(f"operator '+' cannot combine {left.kind} and {right.kind}")
                return left if left.kind != "unknown" else right
            if op in ("-", "*", "/", "%"):
                if left.kind not in ("number", "unknown") or right.kind not in ("number", "unknown"):
                    self.error(f"operator '{op}' requires numbers, got {left.kind} and {right.kind}")
                return NUMBER
        if kind == "call":
            callee = node[1]
            args = [self.expression(arg) for arg in node[2]]
            if callee[0] == "name":
                name = callee[1]
                returns = {
                    "print": NIL, "assert": NIL, "input": STRING, "len": NUMBER,
                    "type": STRING, "str": STRING, "int": NUMBER, "float": NUMBER,
                    "range": TypeInfo("array", "number"), "abs": NUMBER, "min": UNKNOWN,
                    "max": UNKNOWN, "sqrt": NUMBER, "floor": NUMBER, "ceil": NUMBER,
                    "round": NUMBER, "append": TypeInfo("array"), "pop": UNKNOWN,
                    "keys": TypeInfo("array"), "values": TypeInfo("array"),
                    "has": BOOL, "delete": BOOL, "sum": NUMBER, "all": BOOL,
                    "any": BOOL, "map": TypeInfo("array"), "filter": TypeInfo("array"),
                    "reduce": UNKNOWN, "upper": STRING, "lower": STRING, "trim": STRING,
                    "split": TypeInfo("array", "string"), "join": STRING,
                    "replace": STRING, "starts_with": BOOL, "ends_with": BOOL,
                    "contains": BOOL,
                }
                if name in returns:
                    return returns[name]
                if name in self.functions:
                    params, result = self.functions[name]
                    if len(args) != len(params):
                        self.error(f"{name}() expects {len(params)} argument(s), got {len(args)}")
                    return result
            self.expression(callee)
            return UNKNOWN
        return UNKNOWN

    @staticmethod
    def _always_returns(statements: list[Any]) -> bool:
        """Return whether every path through a statement list must return.

        Loops and try/match constructs are deliberately treated as potentially
        falling through until their control-flow semantics are modelled here.
        """
        for statement in statements:
            kind = statement[0]
            if kind == "return":
                return True
            if kind == "if":
                yes_returns = StaticTypeChecker._always_returns(statement[2])
                no_returns = StaticTypeChecker._always_returns(statement[3])
                if yes_returns and no_returns:
                    return True
            if kind == "match":
                cases = statement[2]
                exhaustive = any(
                    pattern[0] == "name" and pattern[1] == "_"
                    for pattern, _body in cases
                )
                if exhaustive and all(
                    StaticTypeChecker._always_returns(body)
                    for _pattern, body in cases
                ):
                    return True
        return False

    @staticmethod
    def _merge_return_types(values: list[TypeInfo], *, complete: bool = True) -> TypeInfo:
        """Infer a precise type only when all function paths return that type."""
        if not values:
            return NIL
        if not complete:
            return UNKNOWN
        first = values[0]
        if all(value == first for value in values[1:]):
            return first
        return UNKNOWN

    def statements(self, statements: list[Any]) -> TypeInfo:
        result = NIL
        for stmt in statements:
            kind = stmt[0]
            if kind == "let":
                if len(stmt) > 3 and stmt[2] is not None:
                    actual = self.expression(stmt[3])
                    expected = TypeInfo(stmt[2])
                    if expected.kind != "any" and not self.compatible(expected, actual):
                        self.error(f"variable '{stmt[1]}' is declared as {expected.kind} but its value is {actual.kind}")
                    self.define(stmt[1], expected if expected.kind != "any" else actual)
                else:
                    self.define(stmt[1], self.expression(stmt[3] if len(stmt) > 3 else stmt[2]))
            elif kind == "assign":
                self.assign(stmt[1], self.expression(stmt[2]))
            elif kind == "set_index":
                collection = self.expression(stmt[1])
                index = self.expression(stmt[2])
                value = self.expression(stmt[3])
                if collection.kind == "array" and not self.compatible(TypeInfo(collection.item), value):
                    self.error(f"cannot store {value.kind} in an array of {collection.item}")
                if collection.kind == "array" and index.kind not in ("number", "unknown"):
                    self.error(f"array index must be a number, got {index.kind}")
            elif kind == "expr":
                result = self.expression(stmt[1])
            elif kind == "fn":
                name, params, body = stmt[1], stmt[2], stmt[3]
                self.define(name, FUNCTION)
                old_scopes, old_functions = self.scopes, self.functions
                self.scopes = [*old_scopes, {param: UNKNOWN for param in params}]
                self.functions = dict(old_functions)
                self.return_types.append([])
                try:
                    self.statements(body)
                    inferred = self._merge_return_types(
                        self.return_types[-1],
                        complete=self._always_returns(body),
                    )
                finally:
                    self.return_types.pop()
                    self.scopes, self.functions = old_scopes, old_functions
                self.functions[name] = (params, inferred)
            elif kind == "if":
                self.expression(stmt[1])
                for branch in (stmt[2], stmt[3]):
                    self.scopes.append({})
                    try:
                        self.statements(branch)
                    finally:
                        self.scopes.pop()
            elif kind == "while":
                self.expression(stmt[1])
                self.scopes.append({})
                try:
                    self.statements(stmt[2])
                finally:
                    self.scopes.pop()
            elif kind == "for":
                iterable = self.expression(stmt[2])
                item = TypeInfo(iterable.item) if iterable.kind == "array" else STRING if iterable.kind == "string" else UNKNOWN
                if iterable.kind not in ("array", "string", "map", "unknown"):
                    self.error(f"for-in requires an iterable, got {iterable.kind}")
                self.scopes.append({stmt[1]: item})
                try:
                    self.statements(stmt[3])
                finally:
                    self.scopes.pop()
            elif kind == "return":
                value_type = NIL if stmt[1] is None else self.expression(stmt[1])
                if self.return_types:
                    self.return_types[-1].append(value_type)
                result = value_type
            elif kind == "throw":
                self.expression(stmt[1])
            elif kind == "import":
                self.define(stmt[2], MAP)
            elif kind == "match":
                self.expression(stmt[1])
                for pattern, body in stmt[2]:
                    self.expression(pattern)
                    self.scopes.append({})
                    try:
                        self.statements(body)
                    finally:
                        self.scopes.pop()
            elif kind == "try":
                self.scopes.append({})
                try:
                    self.statements(stmt[1])
                finally:
                    self.scopes.pop()
                if stmt[3] is not None:
                    self.scopes.append({stmt[2]: STRING})
                    try:
                        self.statements(stmt[3])
                    finally:
                        self.scopes.pop()
                if stmt[4] is not None:
                    self.scopes.append({})
                    try:
                        self.statements(stmt[4])
                    finally:
                        self.scopes.pop()
        return result


def check_types(source: str, source_name: str = "<source>") -> None:
    """Parse and conservatively type-check Aura source without executing it."""
    statements = Parser(Lexer(source).scan()).program()
    StaticTypeChecker(source_name).statements(statements)
