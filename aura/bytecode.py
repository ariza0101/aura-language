"""Aura bytecode compiler and stack virtual machine.

The VM compiles Aura's parsed tuple AST into explicit instructions. This first
backend intentionally supports the complete expression/collection/control-flow
subset listed in SUPPORTED_NODES; unsupported syntax fails at compile time
instead of silently falling back to the tree-walking interpreter.
"""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any

from . import AuraError, AuraThrown, Environment, Interpreter, Lexer, LoopSignal, Parser, ReturnSignal


@dataclass(frozen=True)
class Instruction:
    op: str
    arg: Any = None


@dataclass
class Bytecode:
    instructions: list[Instruction]
    source_name: str = "<source>"

    def disassemble(self) -> str:
        lines = []
        for index, instruction in enumerate(self.instructions):
            arg = "" if instruction.arg is None else f" {instruction.arg!r}"
            lines.append(f"{index:04d}  {instruction.op}{arg}")
        return "\n".join(lines)


class Compiler:
    """Compile Aura AST nodes into stack-machine instructions."""

    def __init__(self, source_name: str = "<source>"):
        self.code: list[Instruction] = []
        self.source_name = source_name
        self.loops: list[dict[str, Any]] = []
        self.scope_depth = 0
        self.function_depth = 0

    def emit(self, op: str, arg: Any = None) -> int:
        self.code.append(Instruction(op, arg))
        return len(self.code) - 1

    def patch(self, position: int, target: int) -> None:
        old = self.code[position]
        self.code[position] = Instruction(old.op, target)

    def enter_scope(self) -> None:
        self.emit("ENTER_SCOPE")
        self.scope_depth += 1

    def exit_scope(self) -> None:
        self.emit("EXIT_SCOPE")
        self.scope_depth -= 1

    def compile(self, statements: list[Any]) -> Bytecode:
        for statement in statements:
            self.statement(statement)
        self.emit("HALT")
        return Bytecode(self.code, self.source_name)

    def statement(self, node: Any) -> None:
        kind = node[0]
        if kind == "import":
            self.emit("IMPORT", (node[1], node[2]))
        elif kind == "let":
            self.expression(node[3] if len(node) > 3 else node[2]); self.emit("DEFINE", node[1])
        elif kind == "assign":
            self.expression(node[2]); self.emit("STORE", node[1])
        elif kind == "set_index":
            self.expression(node[1]); self.expression(node[2]); self.expression(node[3])
            self.emit("SET_INDEX")
        elif kind == "expr":
            self.expression(node[1]); self.emit("RESULT")
        elif kind == "fn":
            nested = Compiler(self.source_name)
            nested.function_depth = self.function_depth + 1
            function_code = nested.compile(node[3])
            self.emit("MAKE_FUNCTION", (node[1], tuple(node[2]), function_code))
            self.emit("DEFINE", node[1])
        elif kind == "throw":
            self.expression(node[1]); self.emit("THROW")
        elif kind == "try":
            self.emit("TRY", (node[1], node[2], node[3], node[4]))
        elif kind == "match":
            self.expression(node[1]); self.emit("MATCH", node[2])
        elif kind == "return":
            if self.function_depth == 0:
                raise AuraError("return can only be used inside a function")
            if node[1] is None:
                self.emit("CONST", None)
            else:
                self.expression(node[1])
            self.emit("RETURN")
        elif kind == "if":
            self.expression(node[1])
            otherwise = self.emit("JUMP_IF_FALSE", -1)
            self.enter_scope()
            for child in node[2]:
                self.statement(child)
            self.exit_scope()
            end = self.emit("JUMP", -1)
            self.patch(otherwise, len(self.code))
            self.enter_scope()
            for child in node[3]:
                self.statement(child)
            self.exit_scope()
            self.patch(end, len(self.code))
        elif kind == "while":
            start = len(self.code)
            self.expression(node[1])
            done = self.emit("JUMP_IF_FALSE", -1)
            loop = {"breaks": [], "continue": start, "scope_depth": self.scope_depth}
            self.loops.append(loop)
            self.enter_scope()
            for child in node[2]:
                self.statement(child)
            self.exit_scope()
            self.emit("JUMP", start)
            end = len(self.code)
            self.patch(done, end)
            for jump in loop["breaks"]:
                self.patch(jump, end)
            self.loops.pop()
        elif kind == "for":
            self.expression(node[2]); self.emit("ITER_INIT")
            start = len(self.code)
            next_item = self.emit("ITER_NEXT", -1)
            loop = {"breaks": [], "continue": -1, "scope_depth": self.scope_depth}
            self.loops.append(loop)
            self.enter_scope()
            self.emit("DEFINE", node[1])
            for child in node[3]:
                self.statement(child)
            self.exit_scope()
            loop["continue"] = len(self.code)
            for jump in loop.get("continues", []):
                self.patch(jump, loop["continue"])
            self.emit("JUMP", start)
            end = len(self.code)
            self.patch(next_item, end)
            for jump in loop["breaks"]:
                self.patch(jump, end)
            self.emit("ITER_END")
            self.loops.pop()
        elif kind == "break":
            if not self.loops:
                raise AuraError("break can only be used inside a loop")
            unwind = self.scope_depth - self.loops[-1]["scope_depth"]
            if unwind:
                self.emit("UNWIND", unwind)
            self.loops[-1]["breaks"].append(self.emit("JUMP", -1))
        elif kind == "continue":
            if not self.loops:
                raise AuraError("continue can only be used inside a loop")
            target = self.loops[-1]["continue"]
            unwind = self.scope_depth - self.loops[-1]["scope_depth"]
            if unwind:
                self.emit("UNWIND", unwind)
            if target == -1:
                self.loops[-1].setdefault("continues", []).append(self.emit("JUMP", -1))
            else:
                self.emit("JUMP", target)
        else:
            raise AuraError(
                f"Bytecode compiler does not yet support statement '{kind}'",
                phase="compile", source=self.source_name,
            )

    def expression(self, node: Any) -> None:
        kind = node[0]
        if kind == "literal":
            self.emit("CONST", node[1])
        elif kind == "name":
            self.emit("LOAD", node[1])
        elif kind == "list":
            for item in node[1]:
                self.expression(item)
            self.emit("BUILD_LIST", len(node[1]))
        elif kind == "map":
            for key, value in node[1]:
                if key[0] == "name":
                    self.emit("CONST", _IdentifierKey(key[1]))
                else:
                    self.expression(key)
                self.expression(value)
            self.emit("BUILD_MAP", len(node[1]))
        elif kind == "index":
            self.expression(node[1]); self.expression(node[2]); self.emit("INDEX")
        elif kind == "slice":
            self.expression(node[1])
            present = []
            for part in node[2:]:
                present.append(part is not None)
                if part is not None:
                    self.expression(part)
            self.emit("SLICE", tuple(present))
        elif kind == "member":
            self.expression(node[1]); self.emit("MEMBER", node[2])
        elif kind == "unary":
            self.expression(node[2]); self.emit("UNARY", node[1])
        elif kind == "binary":
            operator, left, right = node[1:]
            self.expression(left)
            if operator in ("and", "or"):
                self.emit("TRUTHY")
                jump = self.emit("JUMP_IF_FALSE" if operator == "and" else "JUMP_IF_TRUE", -1)
                self.expression(right); self.emit("TRUTHY")
                end = self.emit("JUMP", -1)
                self.patch(jump, len(self.code))
                self.emit("CONST", operator == "or")
                self.patch(end, len(self.code))
            else:
                self.expression(right); self.emit("BINARY", operator)
        elif kind == "call":
            self.expression(node[1])
            for arg in node[2]:
                self.expression(arg)
            self.emit("CALL", len(node[2]))
        else:
            raise AuraError(
                f"Bytecode compiler does not yet support expression '{kind}'",
                phase="compile", source=self.source_name,
            )


@dataclass
class VMFunction:
    name: str
    params: tuple[str, ...]
    code: Bytecode
    closure: Environment
    vm: "VirtualMachine"

    def __call__(self, *args: Any) -> Any:
        if len(args) != len(self.params):
            raise AuraError(
                f"{self.name}() expects {len(self.params)} argument(s), got {len(args)}"
            )
        local = Environment(self.closure)
        for name, value in zip(self.params, args):
            local.define(name, value)
        try:
            return self.vm.run(self.code, environment=local)
        except ReturnSignal as signal:
            return signal.value
        except LoopSignal as signal:
            raise AuraError(f"{signal.kind} can only be used inside a loop in the same function") from signal


class VirtualMachine:
    """Verified, deterministic stack VM for compiled Aura bytecode."""

    def __init__(self, output=print, input_fn=input):
        self.runtime = Interpreter(output=output, input_fn=input_fn)

    @staticmethod
    def _truthy(value: Any) -> bool:
        return Interpreter.truthy(value)

    def run(self, bytecode: Bytecode, environment: Environment | None = None) -> Any:
        self.verify(bytecode)
        stack: list[Any] = []
        scopes = [environment if environment is not None else self.runtime.globals]
        iterators: list[Any] = []
        ip = 0
        result = None
        instructions = bytecode.instructions
        while ip < len(instructions):
            instruction = instructions[ip]
            ip += 1
            op, arg = instruction.op, instruction.arg
            env = scopes[-1]
            try:
                if op == "CONST":
                    stack.append(arg)
                elif op == "IMPORT":
                    module_path, alias = arg
                    previous_path = self.runtime.current_path
                    try:
                        if not bytecode.source_name.startswith("<"):
                            self.runtime.current_path = Path(bytecode.source_name).expanduser().resolve()
                        env.define(alias, self.runtime.load_module(module_path))
                    finally:
                        self.runtime.current_path = previous_path
                elif op == "THROW":
                    raise AuraThrown(stack.pop())
                elif op == "MATCH":
                    value = stack.pop()
                    for pattern, body in arg:
                        wildcard = pattern[0] == "name" and pattern[1] == "_"
                        if wildcard or value == self.runtime.evaluate(pattern, env):
                            self.runtime.execute(body, Environment(env))
                            break
                elif op == "TRY":
                    body, catch_name, catch_body, finally_body = arg
                    pending = None
                    try:
                        try:
                            self.runtime.execute(body, Environment(env))
                        except AuraThrown as exc:
                            if catch_body is None:
                                pending = exc
                            else:
                                local = Environment(env)
                                local.define(catch_name, exc.value)
                                self.runtime.execute(catch_body, local)
                        except AuraError as exc:
                            if catch_body is None:
                                pending = exc
                            else:
                                local = Environment(env)
                                local.define(catch_name, str(exc))
                                self.runtime.execute(catch_body, local)
                        except (ReturnSignal, LoopSignal) as signal:
                            pending = signal
                    finally:
                        if finally_body is not None:
                            self.runtime.execute(finally_body, Environment(env))
                    if pending is not None:
                        raise pending
                elif op == "LOAD":
                    stack.append(env.get(arg))
                elif op == "DEFINE":
                    env.define(arg, stack.pop())
                elif op == "STORE":
                    env.assign(arg, stack.pop())
                elif op == "RESULT":
                    result = stack.pop()
                elif op == "POP":
                    stack.pop()
                elif op == "BUILD_LIST":
                    values = stack[-arg:] if arg else []
                    if arg: del stack[-arg:]
                    stack.append(values)
                elif op == "BUILD_MAP":
                    values = stack[-2 * arg:] if arg else []
                    if arg: del stack[-2 * arg:]
                    mapping = {}
                    for offset in range(0, len(values), 2):
                        key, value = values[offset], values[offset + 1]
                        if isinstance(key, _IdentifierKey):
                            try:
                                key = env.get(key.name)
                            except AuraError:
                                key = key.name
                        try:
                            mapping[key] = value
                        except TypeError as exc:
                            raise AuraError(f"Map keys must be hashable: {exc}") from exc
                    stack.append(mapping)
                elif op == "INDEX":
                    index, collection = stack.pop(), stack.pop()
                    try:
                        stack.append(collection[index])
                    except (IndexError, KeyError, TypeError) as exc:
                        raise AuraError(f"Invalid index: {exc}") from exc
                elif op == "SLICE":
                    values = [stack.pop() if present else None for present in reversed(arg)]
                    values.reverse()
                    collection = stack.pop()
                    if not isinstance(collection, (list, str)):
                        raise AuraError("Slicing expects an array or string")
                    if any(value is not None and type(value) is not int for value in values):
                        raise AuraError("Slice indexes must be integers")
                    if len(values) == 3 and values[2] == 0:
                        raise AuraError("Invalid slice: step cannot be zero")
                    stack.append(collection[slice(*values)])
                elif op == "MEMBER":
                    target = stack.pop()
                    if isinstance(target, dict) and arg in target:
                        stack.append(target[arg])
                    else:
                        raise AuraError(f"Module or map has no member '{arg}'")
                elif op == "UNARY":
                    value = stack.pop()
                    stack.append(-value if arg == "-" else not self._truthy(value))
                elif op == "TRUTHY":
                    stack.append(self._truthy(stack.pop()))
                elif op == "BINARY":
                    right, left = stack.pop(), stack.pop()
                    operations = {
                        "+": lambda: left + right, "-": lambda: left - right,
                        "*": lambda: left * right, "/": lambda: left / right,
                        "%": lambda: left % right, "==": lambda: left == right,
                        "!=": lambda: left != right, "<": lambda: left < right,
                        "<=": lambda: left <= right, ">": lambda: left > right,
                        ">=": lambda: left >= right,
                    }
                    try:
                        stack.append(operations[arg]())
                    except (TypeError, ZeroDivisionError) as exc:
                        raise AuraError(f"Invalid operation '{arg}': {exc}") from exc
                elif op == "MAKE_FUNCTION":
                    name, params, function_code = arg
                    stack.append(VMFunction(name, params, function_code, env, self))
                elif op == "RETURN":
                    return stack.pop()
                elif op == "CALL":
                    args = stack[-arg:] if arg else []
                    if arg: del stack[-arg:]
                    callee = stack.pop()
                    if not callable(callee):
                        raise AuraError("Only built-in/host functions are currently callable in VM mode")
                    try:
                        stack.append(callee(*args))
                    except (TypeError, ValueError, OverflowError) as exc:
                        raise AuraError(f"Built-in call failed: {exc}") from exc
                elif op == "ENTER_SCOPE":
                    scopes.append(Environment(env))
                elif op == "EXIT_SCOPE":
                    if len(scopes) == 1:
                        raise AuraError("Invalid bytecode scope underflow")
                    scopes.pop()
                elif op == "UNWIND":
                    if arg < 0 or arg >= len(scopes):
                        raise AuraError("Invalid bytecode scope unwind")
                    del scopes[len(scopes) - arg:]
                elif op == "JUMP":
                    ip = arg
                elif op == "JUMP_IF_FALSE":
                    if not self._truthy(stack.pop()):
                        ip = arg
                elif op == "JUMP_IF_TRUE":
                    if self._truthy(stack.pop()):
                        ip = arg
                elif op == "SET_INDEX":
                    value, index, collection = stack.pop(), stack.pop(), stack.pop()
                    try:
                        if not isinstance(collection, (list, dict)):
                            raise TypeError("only arrays and maps support indexed assignment")
                        collection[index] = value
                    except (IndexError, KeyError, TypeError) as exc:
                        raise AuraError(f"Invalid indexed assignment: {exc}") from exc
                elif op == "ITER_INIT":
                    collection = stack.pop()
                    if not isinstance(collection, (list, dict, str)):
                        raise AuraError("for-in loop requires an iterable value")
                    iterators.append(iter(tuple(collection)))
                elif op == "ITER_NEXT":
                    if not iterators:
                        raise AuraError("Invalid bytecode iterator state")
                    try:
                        stack.append(next(iterators[-1]))
                    except StopIteration:
                        ip = arg
                elif op == "ITER_END":
                    if iterators:
                        iterators.pop()
                elif op == "HALT":
                    return result
                else:
                    raise AuraError(f"Unknown bytecode opcode '{op}'")
            except AuraError:
                raise
            except (ArithmeticError, IndexError, KeyError, TypeError, ValueError) as exc:
                raise AuraError(f"VM operation '{op}' failed: {exc}") from exc
        return result

    @staticmethod
    def verify(bytecode: Bytecode) -> None:
        """Reject malformed instructions and invalid jump destinations."""
        size = len(bytecode.instructions)
        known = {
            "CONST", "IMPORT", "THROW", "TRY", "MATCH", "LOAD", "DEFINE", "STORE", "RESULT", "POP", "BUILD_LIST",
            "BUILD_MAP", "INDEX", "SLICE", "MEMBER", "UNARY", "TRUTHY",
            "BINARY", "MAKE_FUNCTION", "RETURN", "CALL", "ENTER_SCOPE", "EXIT_SCOPE", "UNWIND", "JUMP",
            "JUMP_IF_FALSE", "JUMP_IF_TRUE", "SET_INDEX", "ITER_INIT",
            "ITER_NEXT", "ITER_END", "HALT",
        }
        for index, instruction in enumerate(bytecode.instructions):
            if instruction.op not in known:
                raise AuraError(f"Invalid bytecode opcode at {index}: {instruction.op}")
            if instruction.op in ("JUMP", "JUMP_IF_FALSE", "JUMP_IF_TRUE", "ITER_NEXT"):
                if type(instruction.arg) is not int or not 0 <= instruction.arg < size:
                    raise AuraError(f"Invalid bytecode jump target at {index}")


@dataclass(frozen=True)
class _IdentifierKey:
    name: str


def _attach_source(error: AuraError, source_name: str) -> AuraError:
    """Attach a file identity to a diagnostic without changing in-memory APIs."""
    if source_name != "<source>" and error.source is None:
        error.source = str(Path(source_name).expanduser().resolve())
    return error


def compile_source(source: str, source_name: str = "<source>") -> Bytecode:
    """Parse and compile Aura source without executing it."""
    try:
        statements = Parser(Lexer(source).scan()).program()
        return Compiler(source_name).compile(statements)
    except AuraError as error:
        raise _attach_source(error, source_name)


def run_source(source: str, output=print, input_fn=input, source_name="<source>") -> Any:
    """Compile Aura source and execute it on the bytecode VM."""
    try:
        return VirtualMachine(output=output, input_fn=input_fn).run(
            compile_source(source, source_name)
        )
    except AuraThrown as signal:
        error = AuraError(f"Uncaught throw: {Interpreter._stringify(signal.value)}")
        raise _attach_source(error, source_name) from signal
    except AuraError as error:
        raise _attach_source(error, source_name)
