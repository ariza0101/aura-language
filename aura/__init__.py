"""Aura language: lexer, parser, and tree-walking interpreter.

This is the deliberately small, tested foundation of Aura. It is not a native
compiler or a security sandbox.
"""
from __future__ import annotations

from dataclasses import dataclass
import math
from pathlib import Path
import re
import sys
from typing import Any, Callable


class AuraError(Exception):
    """An Aura error with a stable machine-readable diagnostic envelope.

    The human-readable message remains compatible with the 0.1 interpreter.
    Location is populated when the existing lexer/parser message includes it.
    """

    def __init__(self, message: str, *, code: str | None = None,
                 phase: str | None = None, line: int | None = None,
                 column: int | None = None, source: str | None = None):
        super().__init__(message)
        match = re.match(r"^\[(\d+):(\d+)\] ", message)
        if match:
            line = line if line is not None else int(match.group(1))
            column = column if column is not None else int(match.group(2))
        self.phase = phase or ("syntax" if match else "runtime")
        self.code = code or {
            "lexical": "AURA1000",
            "syntax": "AURA2000",
            "runtime": "AURA3000",
        }.get(self.phase, "AURA0000")
        self.line = line
        self.column = column
        self.source = source

    def to_dict(self) -> dict[str, Any]:
        """Return a stable, JSON-serialisable diagnostic representation."""
        return {
            "code": self.code,
            "phase": self.phase,
            "message": str(self),
            "source": self.source,
            "line": self.line,
            "column": self.column,
        }


@dataclass(frozen=True)
class Token:
    kind: str
    value: Any
    line: int
    column: int


class Lexer:
    KEYWORDS = {"let", "fn", "return", "if", "else", "while", "for", "in", "break", "continue", "true", "false", "nil", "and", "or", "not", "import", "as", "try", "catch", "throw", "finally", "elif", "match", "case"}

    def __init__(self, source: str):
        self.source = source
        self.i = 0
        self.line = 1
        self.column = 1
        self.tokens: list[Token] = []

    def advance(self) -> str:
        ch = self.source[self.i]
        self.i += 1
        if ch == "\n":
            self.line += 1
            self.column = 1
        else:
            self.column += 1
        return ch

    def add(self, kind: str, value: Any, line: int, column: int) -> None:
        self.tokens.append(Token(kind, value, line, column))

    def scan(self) -> list[Token]:
        while self.i < len(self.source):
            ch = self.source[self.i]
            line, col = self.line, self.column
            if ch in " \t\r":
                self.advance()
            elif ch == "\n":
                self.advance()
                self.add("NEWLINE", "\n", line, col)
            elif ch == "#":
                while self.i < len(self.source) and self.source[self.i] != "\n":
                    self.advance()
            elif ch.isdigit():
                self.number(line, col)
            elif ch.isalpha() or ch == "_":
                self.identifier(line, col)
            elif ch in "\"'":
                self.string(line, col, ch)
            else:
                two = self.source[self.i:self.i + 2]
                if two in ("==", "!=", "<=", ">="):
                    self.advance(); self.advance()
                    self.add("OP", two, line, col)
                elif ch in "+-*/%<>=!":
                    self.advance()
                    self.add("OP", ch, line, col)
                elif ch in "(){} ,;[]:.":
                    self.advance()
                    if ch != " ":
                        self.add(ch, ch, line, col)
                else:
                    raise AuraError(f"[{line}:{col}] Unexpected character {ch!r}", phase="lexical")
        self.add("EOF", None, self.line, self.column)
        return self.tokens

    def number(self, line: int, col: int) -> None:
        start = self.i
        while self.i < len(self.source) and self.source[self.i].isdigit():
            self.advance()
        if self.i < len(self.source) and self.source[self.i] == "." and self.i + 1 < len(self.source) and self.source[self.i + 1].isdigit():
            self.advance()
            while self.i < len(self.source) and self.source[self.i].isdigit():
                self.advance()
        if self.i < len(self.source) and self.source[self.i] in "eE":
            exponent_line, exponent_col = self.line, self.column
            self.advance()
            if self.i < len(self.source) and self.source[self.i] in "+-":
                self.advance()
            exponent_start = self.i
            while self.i < len(self.source) and self.source[self.i].isdigit():
                self.advance()
            if self.i == exponent_start:
                raise AuraError(f"[{exponent_line}:{exponent_col}] Expected digits in numeric exponent", phase="lexical")
        raw = self.source[start:self.i]
        self.add("NUMBER", float(raw) if "." in raw or "e" in raw.lower() else int(raw), line, col)

    def identifier(self, line: int, col: int) -> None:
        start = self.i
        while self.i < len(self.source) and (self.source[self.i].isalnum() or self.source[self.i] == "_"):
            self.advance()
        word = self.source[start:self.i]
        self.add("OP" if word in ("and", "or", "not") else word.upper() if word in self.KEYWORDS else "IDENT", word, line, col)

    def string(self, line: int, col: int, quote: str) -> None:
        self.advance()
        chars: list[str] = []
        escapes = {"n": "\n", "r": "\r", "t": "\t", "\\": "\\", '"': '"', "'": "'"}
        while self.i < len(self.source) and self.source[self.i] != quote:
            ch = self.advance()
            if ch == "\n":
                raise AuraError(f"[{line}:{col}] Newline in string literal", phase="lexical")
            if ch == "\\":
                if self.i >= len(self.source):
                    break
                escaped = self.advance()
                chars.append(escapes.get(escaped, escaped))
            else:
                chars.append(ch)
        if self.i >= len(self.source):
            raise AuraError(f"[{line}:{col}] Unterminated string", phase="lexical")
        self.advance()
        self.add("STRING", "".join(chars), line, col)


class Parser:
    def __init__(self, tokens: list[Token]):
        self.tokens = tokens
        self.i = 0

    def peek(self) -> Token:
        return self.tokens[self.i]

    def at(self, *kinds: str) -> bool:
        return self.peek().kind in kinds

    def take(self) -> Token:
        token = self.peek()
        self.i += 1
        return token

    def match(self, *kinds: str) -> bool:
        if self.at(*kinds):
            self.take()
            return True
        return False

    def expect(self, kind: str, message: str | None = None) -> Token:
        if not self.at(kind):
            t = self.peek()
            raise AuraError(f"[{t.line}:{t.column}] {message or f'Expected {kind}, got {t.kind}'}")
        return self.take()

    def separators(self) -> None:
        while self.match("NEWLINE", ";"):
            pass

    def program(self) -> list[Any]:
        statements = []
        self.separators()
        while not self.at("EOF"):
            statements.append(self.statement())
            if not self.at("EOF", "}", "NEWLINE", ";"):
                t = self.peek()
                raise AuraError(f"[{t.line}:{t.column}] Expected a new line or ';' between statements")
            self.separators()
        return statements

    def block(self) -> list[Any]:
        self.expect("{", "Expected '{' to begin block")
        self.separators()
        body = []
        while not self.at("}", "EOF"):
            body.append(self.statement())
            if not self.at("}", "NEWLINE", ";"):
                t = self.peek()
                raise AuraError(f"[{t.line}:{t.column}] Expected a new line or ';' in block")
            self.separators()
        self.expect("}", "Expected '}' to close block")
        return body

    def if_statement(self):
        condition = self.expression()
        yes = self.block()
        saved = self.i
        self.separators()
        if self.match("ELIF"):
            no = [self.if_statement()]
        elif self.match("ELSE"):
            if self.at("IF"):
                no = [self.statement()]
            else:
                no = self.block()
        else:
            self.i = saved
            no = []
        return ("if", condition, yes, no)

    def statement(self) -> Any:
        if self.match("IMPORT"):
            module_path = self.expect("STRING", "Expected a quoted module path after import").value
            self.expect("AS", "Expected as after module path")
            alias = self.expect("IDENT", "Expected module alias after as").value
            return ("import", module_path, alias)
        if self.match("LET"):
            name = self.expect("IDENT", "Expected variable name").value
            annotation = None
            if self.match(":"):
                annotation = self.expect("IDENT", "Expected a type name after ':'").value
                if annotation not in ("number", "string", "bool", "nil", "array", "map", "any"):
                    token = self.tokens[self.i - 1]
                    raise AuraError(f"[{token.line}:{token.column}] Unknown type '{annotation}'")
            self.expect("OP", "Expected '=' after variable name or type annotation")
            # The operator token must specifically be '='.
            if self.tokens[self.i - 1].value != "=":
                t = self.tokens[self.i - 1]
                raise AuraError(f"[{t.line}:{t.column}] Expected '=' after variable name or type annotation")
            return ("let", name, annotation, self.expression())
        if self.match("FN"):
            name = self.expect("IDENT", "Expected function name").value
            self.expect("(", "Expected '(' after function name")
            params = []
            if not self.at(")"):
                params.append(self.expect("IDENT", "Expected parameter name").value)
                while self.match(","):
                    params.append(self.expect("IDENT", "Expected parameter name").value)
            self.expect(")")
            if len(params) != len(set(params)):
                raise AuraError("Duplicate function parameter")
            return ("fn", name, params, self.block())
        if self.match("RETURN"):
            value = None if self.at("NEWLINE", ";", "}", "EOF") else self.expression()
            return ("return", value)
        if self.match("THROW"):
            return ("throw", self.expression())
        if self.match("TRY"):
            body = self.block()
            self.separators()
            catch_name = None
            catch_body = None
            finally_body = None
            if self.match("CATCH"):
                catch_name = self.expect("IDENT", "Expected a catch variable after 'catch'").value
                catch_body = self.block()
            saved = self.i
            self.separators()
            if self.match("FINALLY"):
                finally_body = self.block()
            else:
                self.i = saved
            if catch_body is None and finally_body is None:
                raise AuraError("Expected 'catch' or 'finally' after try block")
            return ("try", body, catch_name, catch_body, finally_body)
        if self.match("MATCH"):
            value = self.expression()
            self.expect("{", "Expected '{' after match value")
            self.separators()
            cases = []
            wildcard_seen = False
            while not self.at("}"):
                self.expect("CASE", "Expected 'case' in match block")
                pattern = self.expression()
                wildcard = pattern[0] == "name" and pattern[1] == "_"
                if wildcard_seen:
                    raise AuraError("Wildcard case must be the final match case")
                wildcard_seen = wildcard
                cases.append((pattern, self.block()))
                self.separators()
            self.expect("}", "Expected '}' to close match block")
            if not cases:
                raise AuraError("match requires at least one case")
            return ("match", value, cases)
        if self.match("IF"):
            return self.if_statement()
        if self.match("WHILE"):
            return ("while", self.expression(), self.block())
        if self.match("FOR"):
            name = self.expect("IDENT", "Expected loop variable after 'for'").value
            self.expect("IN", "Expected 'in' after loop variable")
            iterable = self.expression()
            return ("for", name, iterable, self.block())
        if self.match("BREAK"):
            return ("break",)
        if self.match("CONTINUE"):
            return ("continue",)
        if self.at("IDENT"):
            saved = self.i
            target = self.expression()
            if self.at("OP") and self.peek().value == "=":
                self.take()
                value = self.expression()
                if target[0] == "name":
                    return ("assign", target[1], value)
                if target[0] == "index":
                    return ("set_index", target[1], target[2], value)
                t = self.peek()
                raise AuraError(f"[{t.line}:{t.column}] Invalid assignment target")
            self.i = saved
        return ("expr", self.expression())

    PRECEDENCE = {"or": 1, "and": 2, "==": 3, "!=": 3, "<": 4, "<=": 4, ">": 4, ">=": 4, "+": 5, "-": 5, "*": 6, "/": 6, "%": 6}

    def expression(self, minimum: int = 1) -> Any:
        token = self.take()
        if token.kind == "NUMBER" or token.kind == "STRING":
            left = ("literal", token.value)
        elif token.kind == "TRUE":
            left = ("literal", True)
        elif token.kind == "FALSE":
            left = ("literal", False)
        elif token.kind == "NIL":
            left = ("literal", None)
        elif token.kind == "IDENT":
            left = ("name", token.value)
        elif token.kind == "[":
            items = []
            self.separators()
            if not self.at("]"):
                items.append(self.expression())
                self.separators()
                while self.match(","):
                    self.separators()
                    if self.at("]"):
                        break
                    items.append(self.expression())
                    self.separators()
            self.expect("]")
            left = ("list", items)
        elif token.kind == "{":
            entries = []
            self.separators()
            if not self.at("}"):
                while True:
                    key = self.expression()
                    self.expect(":", "Expected ':' between map key and value")
                    value = self.expression()
                    entries.append((key, value))
                    self.separators()
                    if not self.match(","):
                        break
                    self.separators()
                    if self.at("}"):
                        break
            self.separators()
            self.expect("}")
            left = ("map", entries)
        elif token.kind == "OP" and token.value in ("-", "!", "not"):
            left = ("unary", token.value, self.expression(7))
        elif token.kind == "(":
            left = self.expression()
            self.expect(")")
        else:
            raise AuraError(f"[{token.line}:{token.column}] Expected an expression")

        while True:
            if self.at("[") and 8 >= minimum:
                self.take()
                start = None if self.at(":", "]") else self.expression()
                if self.match(":"):
                    end = None if self.at(":", "]") else self.expression()
                    step = None
                    if self.match(":"):
                        step = None if self.at("]") else self.expression()
                    self.expect("]", "Expected ']' after slice")
                    left = ("slice", left, start, end, step)
                else:
                    if start is None:
                        token = self.peek()
                        raise AuraError(f"[{token.line}:{token.column}] Empty index")
                    self.expect("]", "Expected ']' after index")
                    left = ("index", left, start)
                continue
            if self.at(".") and 8 >= minimum:
                self.take()
                name = self.expect("IDENT", "Expected member name after dot").value
                left = ("member", left, name)
                continue
            if self.at("(") and 8 >= minimum:
                self.take()
                args = []
                if not self.at(")"):
                    args.append(self.expression())
                    while self.match(","):
                        args.append(self.expression())
                self.expect(")")
                left = ("call", left, args)
                continue
            if not self.at("OP"):
                break
            op = self.peek().value
            precedence = self.PRECEDENCE.get(op)
            if precedence is None or precedence < minimum:
                break
            self.take()
            right = self.expression(precedence + 1)
            left = ("binary", op, left, right)
        return left


class Environment:
    def __init__(self, parent: Environment | None = None):
        self.values: dict[str, Any] = {}
        self.parent = parent

    def define(self, name: str, value: Any) -> None:
        self.values[name] = value

    def get(self, name: str) -> Any:
        if name in self.values:
            return self.values[name]
        if self.parent:
            return self.parent.get(name)
        raise AuraError(f"Undefined name '{name}'")

    def assign(self, name: str, value: Any) -> None:
        if name in self.values:
            self.values[name] = value
        elif self.parent:
            self.parent.assign(name, value)
        else:
            raise AuraError(f"Cannot assign undefined name '{name}'")


@dataclass
class Function:
    name: str
    params: list[str]
    body: list[Any]
    closure: Environment


class ReturnSignal(Exception):
    def __init__(self, value: Any):
        self.value = value


class LoopSignal(Exception):
    def __init__(self, kind: str):
        self.kind = kind


class AuraThrown(Exception):
    """An explicit value thrown by Aura source code."""

    def __init__(self, value: Any):
        self.value = value


class Interpreter:
    def __init__(self, output: Callable[[str], None] = print, input_fn: Callable[[str], str] = input):
        self.output = output
        self.input_fn = input_fn
        self.globals = Environment()
        self.current_path: Path | None = None
        self.module_cache: dict[Path, dict[str, Any]] = {}
        self.loading_modules: list[Path] = []
        self.builtin_names = self._install_builtins()

    @classmethod
    def _stringify(cls, value: Any) -> str:
        if value is None:
            return "nil"
        if value is True:
            return "true"
        if value is False:
            return "false"
        if isinstance(value, list):
            return "[" + ", ".join(cls._stringify(item) for item in value) + "]"
        if isinstance(value, dict):
            pairs = (f"{cls._stringify(key)}: {cls._stringify(item)}" for key, item in value.items())
            return "{" + ", ".join(pairs) + "}"
        return str(value)

    def _install_builtins(self, env: Environment | None = None) -> set[str]:
        builtins = {
            "print": lambda *xs: self.output(" ".join(self._stringify(x) for x in xs)),
            "assert": self._assert,
            "input": lambda prompt="": self.input_fn(str(prompt)),
            "len": len,
            "type": lambda x: "nil" if x is None else ("bool" if isinstance(x, bool) else "number" if isinstance(x, (int, float)) else "string" if isinstance(x, str) else "array" if isinstance(x, list) else "map" if isinstance(x, dict) else type(x).__name__),
            "str": self._stringify,
            "int": int,
            "float": float,
            "range": lambda *xs: list(range(*[int(x) for x in xs])),
            "abs": abs,
            "min": min,
            "max": max,
            "sqrt": math.sqrt,
            "floor": self._floor,
            "ceil": self._ceil,
            "round": self._round,
            "append": self._append,
            "pop": self._pop,
            "keys": lambda value: list(value.keys()) if isinstance(value, dict) else self._collection_error("keys", "a map"),
            "values": lambda value: list(value.values()) if isinstance(value, dict) else self._collection_error("values", "a map"),
            "has": self._has,
            "delete": self._delete,
            "sum": self._sum,
            "all": self._all,
            "any": self._any,
            "map": self._map,
            "filter": self._filter,
            "reduce": self._reduce,
            "upper": lambda value: self._string_operation("upper", value, str.upper),
            "lower": lambda value: self._string_operation("lower", value, str.lower),
            "trim": lambda value: self._string_operation("trim", value, str.strip),
            "split": self._split,
            "join": self._join,
            "replace": self._replace,
            "starts_with": self._starts_with,
            "ends_with": self._ends_with,
            "contains": self._contains,
            "enumerate": self._enumerate,
            "zip": self._zip,
            "sorted": self._sorted,
            "reversed": self._reversed,
        }
        target = env or self.globals
        for name, value in builtins.items():
            target.define(name, value)
        return set(builtins)


    @staticmethod
    def _assert(condition: Any, message: Any = "Assertion failed") -> None:
        """Raise an Aura error when a condition is false under Aura truthiness."""
        if not Interpreter.truthy(condition):
            raise AuraError(Interpreter._stringify(message))
        return None

    @staticmethod
    def _string_operation(name: str, value: Any, operation: Callable[[str], str]) -> str:
        if not isinstance(value, str):
            raise AuraError(f"{name}() expects a string")
        return operation(value)

    @staticmethod
    def _split(value: Any, separator: Any = None) -> list[str]:
        if not isinstance(value, str) or (separator is not None and not isinstance(separator, str)):
            raise AuraError("split() expects a string and an optional string separator")
        try:
            return value.split(separator)
        except ValueError as exc:
            raise AuraError(f"split() failed: {exc}") from exc

    @staticmethod
    def _join(separator: Any, values: Any) -> str:
        if not isinstance(separator, str) or not isinstance(values, list):
            raise AuraError("join() expects a string separator and an array of strings")
        if not all(isinstance(value, str) for value in values):
            raise AuraError("join() array items must all be strings")
        return separator.join(values)

    @staticmethod
    def _replace(value: Any, old: Any, new: Any) -> str:
        if not all(isinstance(item, str) for item in (value, old, new)):
            raise AuraError("replace() expects three strings")
        return value.replace(old, new)

    @staticmethod
    def _starts_with(value: Any, prefix: Any) -> bool:
        if not isinstance(value, str) or not isinstance(prefix, str):
            raise AuraError("starts_with() expects two strings")
        return value.startswith(prefix)

    @staticmethod
    def _ends_with(value: Any, suffix: Any) -> bool:
        if not isinstance(value, str) or not isinstance(suffix, str):
            raise AuraError("ends_with() expects two strings")
        return value.endswith(suffix)

    @staticmethod
    def _contains(value: Any, part: Any) -> bool:
        if not isinstance(value, str) or not isinstance(part, str):
            raise AuraError("contains() expects two strings")
        return part in value

    @staticmethod
    def _collection_error(name: str, expected: str) -> Any:
        raise AuraError(f"{name}() expects {expected}")

    @staticmethod
    def _enumerate(values: Any, start: Any = 0) -> list[list[Any]]:
        if not isinstance(values, (list, str)):
            raise AuraError("enumerate() expects an array or string")
        if type(start) is not int:
            raise AuraError("enumerate() start must be an integer")
        return [[index, value] for index, value in enumerate(values, start)]

    @staticmethod
    def _zip(*values: Any) -> list[list[Any]]:
        if any(not isinstance(value, (list, str)) for value in values):
            raise AuraError("zip() expects arrays or strings")
        return [list(items) for items in zip(*values)]

    @staticmethod
    def _sorted(values: Any) -> list[Any]:
        if not isinstance(values, list):
            raise AuraError("sorted() expects an array")
        try:
            return sorted(values)
        except TypeError as exc:
            raise AuraError(f"sorted() items cannot be compared: {exc}") from exc

    @staticmethod
    def _reversed(values: Any) -> list[Any]:
        if not isinstance(values, (list, str)):
            raise AuraError("reversed() expects an array or string")
        return list(reversed(values))

    @staticmethod
    def _numeric_argument(name: str, value: Any) -> int | float:
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise AuraError(f"{name}() expects a number")
        return value

    @staticmethod
    def _floor(value: Any) -> int:
        return math.floor(Interpreter._numeric_argument("floor", value))

    @staticmethod
    def _ceil(value: Any) -> int:
        return math.ceil(Interpreter._numeric_argument("ceil", value))

    @staticmethod
    def _round(value: Any, digits: Any = None) -> int | float:
        number = Interpreter._numeric_argument("round", value)
        if digits is None:
            return round(number)
        if isinstance(digits, bool) or not isinstance(digits, int):
            raise AuraError("round() digits must be an integer")
        return round(number, digits)

    @staticmethod
    def _append(collection: Any, value: Any) -> Any:
        if not isinstance(collection, list):
            raise AuraError("append() expects an array")
        collection.append(value)
        return collection

    @staticmethod
    def _pop(collection: Any, index: Any = -1) -> Any:
        if not isinstance(collection, list):
            raise AuraError("pop() expects an array")
        try:
            return collection.pop(index)
        except (IndexError, TypeError) as exc:
            raise AuraError(f"pop() failed: {exc}") from exc

    @staticmethod
    def _delete(collection: Any, key: Any) -> bool:
        """Delete a key from a map and report whether it was present."""
        if not isinstance(collection, dict):
            raise AuraError("delete() expects a map")
        try:
            if key not in collection:
                return False
            del collection[key]
            return True
        except TypeError as exc:
            raise AuraError("delete() map key must be hashable") from exc

    @staticmethod
    def _has(collection: Any, value: Any) -> bool:
        if not isinstance(collection, (list, dict, str)):
            raise AuraError("has() expects an array, map, or string")
        return value in collection

    @staticmethod
    def _sum(values: Any) -> int | float:
        if not isinstance(values, list):
            raise AuraError("sum() expects an array of numbers")
        if any(isinstance(value, bool) or not isinstance(value, (int, float)) for value in values):
            raise AuraError("sum() array items must all be numbers")
        return sum(values)

    @staticmethod
    def _all(values: Any) -> bool:
        if not isinstance(values, list):
            raise AuraError("all() expects an array")
        return all(Interpreter.truthy(value) for value in values)

    @staticmethod
    def _any(values: Any) -> bool:
        if not isinstance(values, list):
            raise AuraError("any() expects an array")
        return any(Interpreter.truthy(value) for value in values)

    def _invoke_callback(self, callback: Any, args: list[Any]) -> Any:
        """Invoke an Aura or host callback from a collection operation."""
        if isinstance(callback, Function):
            if len(args) != len(callback.params):
                raise AuraError(
                    f"{callback.name}() expects {len(callback.params)} argument(s), got {len(args)}"
                )
            local = Environment(callback.closure)
            for name, value in zip(callback.params, args):
                local.define(name, value)
            try:
                self.execute(callback.body, local)
            except ReturnSignal as signal:
                return signal.value
            except LoopSignal as signal:
                raise AuraError(
                    f"{signal.kind} can only be used inside a loop in the same function"
                ) from signal
            return None
        if callable(callback):
            try:
                return callback(*args)
            except (TypeError, ValueError, OverflowError) as exc:
                raise AuraError(f"Collection callback failed: {exc}") from exc
        raise AuraError("Collection operation expects a function callback")

    def _map(self, values: Any, callback: Any) -> list[Any]:
        if not isinstance(values, list):
            raise AuraError("map() expects an array as its first argument")
        return [self._invoke_callback(callback, [value]) for value in values]

    def _filter(self, values: Any, callback: Any) -> list[Any]:
        if not isinstance(values, list):
            raise AuraError("filter() expects an array as its first argument")
        return [
            value for value in values
            if self.truthy(self._invoke_callback(callback, [value]))
        ]

    def _reduce(self, values: Any, initial: Any, callback: Any) -> Any:
        if not isinstance(values, list):
            raise AuraError("reduce() expects an array as its first argument")
        result = initial
        for value in values:
            result = self._invoke_callback(callback, [result, value])
        return result

    def run(self, source: str, source_path: str | Path | None = None) -> Any:
        previous_path = self.current_path
        if source_path is not None:
            self.current_path = Path(source_path).expanduser().resolve()
        try:
            tokens = Lexer(source).scan()
            statements = Parser(tokens).program()
            try:
                return self.execute(statements, self.globals)
            except ReturnSignal as signal:
                raise AuraError("return can only be used inside a function") from signal
            except LoopSignal as signal:
                raise AuraError(f"{signal.kind} can only be used inside a loop") from signal
            except AuraThrown as signal:
                raise AuraError(f"Uncaught throw: {self._stringify(signal.value)}") from signal
        except AuraError as error:
            # Preserve in-memory diagnostics as source=None for API compatibility,
            # but attach the canonical file path whenever execution came from disk.
            if source_path is not None and error.source is None:
                error.source = str(Path(source_path).expanduser().resolve())
            raise
        finally:
            self.current_path = previous_path

    def run_file(self, path: str | Path) -> Any:
        """Run a source file, resolving imports relative to that file."""
        file_path = Path(path).expanduser().resolve()
        source = file_path.read_text(encoding="utf-8")
        return self.run(source, source_path=file_path)

    def load_module(self, module_path: str) -> dict[str, Any]:
        if self.current_path is None:
            raise AuraError("import requires running an Aura file; use Interpreter.run_file() or the CLI")
        requested = Path(module_path)
        if requested.is_absolute():
            raise AuraError("module imports must use paths relative to the importing file")
        resolved = (self.current_path.parent / requested).resolve()
        if resolved in self.module_cache:
            return self.module_cache[resolved]
        if resolved in self.loading_modules:
            chain = " -> ".join(path.name for path in [*self.loading_modules, resolved])
            raise AuraError(f"Circular module import: {chain}")
        if resolved.suffix != ".aura":
            raise AuraError("Aura module paths must end with .aura")
        if not resolved.is_file():
            raise AuraError(f"Module file not found: {module_path}")
        module_env = Environment()
        self._install_builtins(module_env)
        self.loading_modules.append(resolved)
        previous_path = self.current_path
        try:
            self.current_path = resolved
            source = resolved.read_text(encoding="utf-8")
            statements = Parser(Lexer(source).scan()).program()
            try:
                self.execute(statements, module_env)
            except ReturnSignal as signal:
                raise AuraError("return can only be used inside a module function") from signal
            except LoopSignal as signal:
                raise AuraError(f"{signal.kind} can only be used inside a loop") from signal
            exports = {name: value for name, value in module_env.values.items()
                       if name not in self.builtin_names}
            self.module_cache[resolved] = exports
            return exports
        except OSError as exc:
            raise AuraError(f"Cannot read module '{module_path}': {exc}") from exc
        finally:
            self.current_path = previous_path
            self.loading_modules.pop()

    def execute(self, statements: list[Any], env: Environment) -> Any:
        result = None
        for stmt in statements:
            result = self.statement(stmt, env)
        return result

    def statement(self, stmt: Any, env: Environment) -> Any:
        kind = stmt[0]
        if kind == "import":
            env.define(stmt[2], self.load_module(stmt[1]))
        elif kind == "let":
            env.define(stmt[1], self.evaluate(stmt[3] if len(stmt) > 3 else stmt[2], env))
        elif kind == "assign":
            env.assign(stmt[1], self.evaluate(stmt[2], env))
        elif kind == "set_index":
            collection = self.evaluate(stmt[1], env)
            index = self.evaluate(stmt[2], env)
            value = self.evaluate(stmt[3], env)
            try:
                if not isinstance(collection, (list, dict)):
                    raise TypeError("only arrays and maps support indexed assignment")
                collection[index] = value
            except (IndexError, KeyError, TypeError) as exc:
                raise AuraError(f"Invalid indexed assignment: {exc}") from exc
        elif kind == "expr":
            return self.evaluate(stmt[1], env)
        elif kind == "fn":
            env.define(stmt[1], Function(stmt[1], stmt[2], stmt[3], env))
        elif kind == "return":
            raise ReturnSignal(None if stmt[1] is None else self.evaluate(stmt[1], env))
        elif kind == "throw":
            raise AuraThrown(self.evaluate(stmt[1], env))
        elif kind == "try":
            pending: BaseException | None = None
            try:
                try:
                    self.execute(stmt[1], Environment(env))
                except AuraThrown as exc:
                    if stmt[3] is None:
                        pending = exc
                    else:
                        local = Environment(env)
                        local.define(stmt[2], exc.value)
                        self.execute(stmt[3], local)
                except AuraError as exc:
                    if stmt[3] is None:
                        pending = exc
                    else:
                        local = Environment(env)
                        local.define(stmt[2], str(exc))
                        self.execute(stmt[3], local)
                except (ReturnSignal, LoopSignal) as signal:
                    pending = signal
            finally:
                if stmt[4] is not None:
                    self.execute(stmt[4], Environment(env))
            if pending is not None:
                raise pending
        elif kind in ("break", "continue"):
            raise LoopSignal(kind)
        elif kind == "match":
            value = self.evaluate(stmt[1], env)
            for pattern, body in stmt[2]:
                wildcard = pattern[0] == "name" and pattern[1] == "_"
                if wildcard or value == self.evaluate(pattern, env):
                    self.execute(body, Environment(env))
                    break
        elif kind == "if":
            self.execute(stmt[2] if self.truthy(self.evaluate(stmt[1], env)) else stmt[3], Environment(env))
        elif kind == "while":
            iterations = 0
            while self.truthy(self.evaluate(stmt[1], env)):
                try:
                    self.execute(stmt[2], Environment(env))
                except LoopSignal as signal:
                    if signal.kind == "break":
                        break
                iterations += 1
                if iterations > 1_000_000:
                    raise AuraError("Loop limit exceeded (1,000,000 iterations)")
        elif kind == "for":
            try:
                collection = self.evaluate(stmt[2], env)
                if not isinstance(collection, (list, dict, str)):
                    raise TypeError("unsupported iterable value")
                # Iterate over a stable snapshot. Mutating the original array or
                # map inside the loop does not add or remove iterations.
                values = iter(tuple(collection))
            except TypeError as exc:
                raise AuraError("for-in loop requires an iterable value") from exc
            iterations = 0
            for value in values:
                local = Environment(env)
                local.define(stmt[1], value)
                try:
                    self.execute(stmt[3], local)
                except LoopSignal as signal:
                    if signal.kind == "break":
                        break
                iterations += 1
                if iterations > 1_000_000:
                    raise AuraError("Loop limit exceeded (1,000,000 iterations)")
        return None

    @staticmethod
    def truthy(value: Any) -> bool:
        return value is not None and value is not False and value != 0 and value != ""

    def evaluate(self, node: Any, env: Environment) -> Any:
        kind = node[0]
        if kind == "literal":
            return node[1]
        if kind == "name":
            return env.get(node[1])
        if kind == "list":
            return [self.evaluate(item, env) for item in node[1]]
        if kind == "map":
            result = {}
            for key_node, value_node in node[1]:
                if key_node[0] == "name":
                    try:
                        key = env.get(key_node[1])
                    except AuraError:
                        # Identifier keys are convenient string-key shorthand when
                        # no variable with that name exists in the current scope.
                        key = key_node[1]
                else:
                    key = self.evaluate(key_node, env)
                try:
                    result[key] = self.evaluate(value_node, env)
                except TypeError as exc:
                    raise AuraError(f"Map keys must be hashable: {exc}") from exc
            return result
        if kind == "index":
            collection = self.evaluate(node[1], env)
            index = self.evaluate(node[2], env)
            try:
                return collection[index]
            except (IndexError, KeyError, TypeError) as exc:
                raise AuraError(f"Invalid index: {exc}") from exc
        if kind == "slice":
            collection = self.evaluate(node[1], env)
            if not isinstance(collection, (list, str)):
                raise AuraError("Slicing expects an array or string")
            bounds = [None if part is None else self.evaluate(part, env) for part in node[2:]]
            if len(bounds) == 3 and type(bounds[2]) is int and bounds[2] == 0:
                raise AuraError("Invalid slice: step cannot be zero")
            if any(value is not None and type(value) is not int for value in bounds):
                raise AuraError("Slice indexes must be integers")
            try:
                return collection[slice(*bounds)]
            except ValueError as exc:
                raise AuraError(f"Invalid slice: {exc}") from exc
        if kind == "member":
            target = self.evaluate(node[1], env)
            if isinstance(target, dict) and node[2] in target:
                return target[node[2]]
            raise AuraError(f"Module or map has no member '{node[2]}'")
        if kind == "unary":
            value = self.evaluate(node[2], env)
            if node[1] == "-":
                return -value
            return not self.truthy(value)
        if kind == "binary":
            op, left_node, right_node = node[1:]
            left = self.evaluate(left_node, env)
            if op == "and":
                return self.truthy(left) and self.truthy(self.evaluate(right_node, env))
            if op == "or":
                return self.truthy(left) or self.truthy(self.evaluate(right_node, env))
            right = self.evaluate(right_node, env)
            operations = {
                "+": lambda: left + right, "-": lambda: left - right,
                "*": lambda: left * right, "/": lambda: left / right,
                "%": lambda: left % right, "==": lambda: left == right,
                "!=": lambda: left != right, "<": lambda: left < right,
                "<=": lambda: left <= right, ">": lambda: left > right,
                ">=": lambda: left >= right,
            }
            try:
                return operations[op]()
            except (TypeError, ZeroDivisionError) as exc:
                raise AuraError(f"Invalid operation '{op}': {exc}") from exc
        if kind == "call":
            callee = self.evaluate(node[1], env)
            args = [self.evaluate(arg, env) for arg in node[2]]
            if isinstance(callee, Function):
                if len(args) != len(callee.params):
                    raise AuraError(f"{callee.name}() expects {len(callee.params)} argument(s), got {len(args)}")
                local = Environment(callee.closure)
                for name, value in zip(callee.params, args):
                    local.define(name, value)
                try:
                    self.execute(callee.body, local)
                except ReturnSignal as signal:
                    return signal.value
                except LoopSignal as signal:
                    raise AuraError(f"{signal.kind} can only be used inside a loop in the same function") from signal
                return None
            if callable(callee):
                try:
                    return callee(*args)
                except (TypeError, ValueError, OverflowError) as exc:
                    raise AuraError(f"Built-in call failed: {exc}") from exc
            raise AuraError("Only functions can be called")
        raise AuraError(f"Unknown expression node: {kind}")


def run(source: str, output: Callable[[str], None] = print) -> Any:
    """Execute Aura source and return the final expression result."""
    return Interpreter(output=output).run(source)


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    if args and args[0] == "vm":
        from .bytecode import run_source
        if len(args) != 2:
            print("Usage: aura vm FILE.aura", file=sys.stderr)
            return 2
        path = Path(args[1])
        try:
            run_source(path.read_text(encoding="utf-8"), source_name=str(path))
        except OSError as exc:
            print(f"aura vm: {exc}", file=sys.stderr)
            return 2
        except AuraError as exc:
            print(f"aura vm: {exc}", file=sys.stderr)
            return 1
        return 0
    if args and args[0] == "check":
        from .check import main as check_main
        return check_main(args[1:])
    if args and args[0] in ("fmt", "format"):
        from .formatting import main as format_main
        return format_main(args[1:])
    if args and args[0] == "lint":
        from .linting import main as lint_main
        return lint_main(args[1:])
    if args and args[0] == "test":
        from .testing import main as testing_main
        return testing_main(args[1:])
    if args and args[0] == "package":
        from .packages import main as packages_main
        return packages_main(args[1:])
    if args and args[0] == "agent":
        from .agent import main as agent_main
        return agent_main(args[1:])
    if args and args[0] == "apps":
        from .apps import main as apps_main
        return apps_main(args[1:])
    if args and args[0] == "skill":
        from .skills import main as skills_main
        return skills_main(args[1:])
    if args and args[0] in ("plugin", "connector"):
        from .extensions import main as extensions_main
        return extensions_main(args)
    if args and args[0] in ("-h", "--help"):
        print("Usage: python -m aura [run] [FILE.aura]")
        print("       python -m aura vm FILE.aura (compile and run on the Aura bytecode VM)")
        print("       python -m aura check FILE.aura [FILE.aura ...] (parse only; no execution)")
        print("       python -m aura fmt [--check] FILE.aura [FILE.aura ...] (format source)")
        print("       python -m aura lint [--fix] FILE.aura [FILE.aura ...] (style checks)")
        print("       python -m aura test [PATH ...] (run Aura test files; default: aura_tests)")
        print("       python -m aura doctor")
        print("       python -m aura package init DIRECTORY --id ID --name NAME")
        print("       python -m aura package validate [MANIFEST.json]")
        print("       python -m aura package lock [DIRECTORY]")
        print("       python -m aura package install [DIRECTORY] (local paths only)")
        print("       python -m aura agent install [DIRECTORY] [--tools all]")
        print("       python -m aura agent list")
        print("       python -m aura skill list")
        print("       python -m aura skill show SKILL_ID")
        print("       python -m aura apps list [--category CATEGORY] [--status STATUS]")
        print("       python -m aura apps show INTEGRATION_ID")
        print("       python -m aura plugin init DIRECTORY --id ID --name NAME")
        print("       python -m aura plugin validate MANIFEST.json")
        print("       python -m aura plugin run MANIFEST.json")
        print("       python -m aura connector init DIRECTORY --id ID --name NAME")
        print("       python -m aura connector validate MANIFEST.json")
        print("       python -m aura --version")
        return 0
    if args and args[0] in ("-V", "--version"):
        print("Aura 0.1.0 (Python-hosted tree-walking interpreter)")
        return 0
    if args and args[0] == "doctor":
        checks = []
        try:
            if sys.version_info < (3, 10):
                raise AuraError("Python 3.10 or newer is required")
            checks.append(f"Python {sys.version_info.major}.{sys.version_info.minor}: OK")
            if run("40 + 2") != 42:
                raise AuraError("Arithmetic smoke test returned an unexpected result")
            checks.append("Arithmetic: OK")
            if run('let items = [1, 2]\nitems[0] = 9\nlet data = {"ok": items[0]}\ndata["next"] = 42\ndata["next"]') != 42:
                raise AuraError("Collections smoke test returned an unexpected result")
            checks.append("Arrays, maps, and indexed assignment: OK")
            if run("let items = [1, 2, 3, 4]\nitems[1:3]") != [2, 3]:
                raise AuraError("Array slicing smoke test returned an unexpected result")
            if run('let word = "AuraLanguage"\nword[4:]') != "Language":
                raise AuraError("String slicing smoke test returned an unexpected result")
            checks.append("Array and string slicing: OK")
            from .apps import load_registry
            try:
                registry = load_registry()
            except ValueError as exc:
                raise AuraError(f"Integration registry check failed: {exc}") from exc
            if not registry["apps"]:
                raise AuraError("Integration registry is empty")
            checks.append(f"Integration registry: OK ({len(registry['apps'])} entries)")
        except AuraError as exc:
            print(f"aura doctor: FAIL: {exc}", file=sys.stderr)
            return 1
        print("Aura doctor: OK")
        for check in checks:
            print(f"- {check}")
        return 0
    if args and args[0] == "run":
        args.pop(0)
    if args:
        path = args[0]
        try:
            Interpreter().run_file(path)
        except OSError as exc:
            print(f"aura: {exc}", file=sys.stderr)
            return 2
        except AuraError as exc:
            print(f"aura: {exc}", file=sys.stderr)
            return 1
        return 0
    print("Aura interactive shell — type :quit to exit")
    interpreter = Interpreter()
    while True:
        try:
            line = input("aura> ")
            if line.strip() == ":quit":
                return 0
            if line.strip():
                interpreter.run(line)
        except (EOFError, KeyboardInterrupt):
            print()
            return 0
        except AuraError as exc:
            print(f"aura: {exc}", file=sys.stderr)


if __name__ == "__main__":
    raise SystemExit(main())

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
    run_source('print(enumerate(["x", "y"]))\\nprint(sorted([3, 1, 2]))', output.append)
    assert output == ["[[0, x], [1, y]]", "[1, 2, 3]"]
