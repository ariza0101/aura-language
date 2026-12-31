# Aura interpreter architecture

## Current execution pipeline

1. The lexer converts source text into tokens and records line/column positions.
2. The recursive-descent / precedence-climbing parser builds a compact internal syntax tree.
3. The tree-walking interpreter evaluates statements and expressions in nested environments.
4. The command-line entry point loads a UTF-8 source file or starts an interactive shell.

## Runtime model

Aura values currently map to Python integers, floats, strings, booleans, `None`, and Python lists returned by built-ins such as `range`. Environments store names and parent links. Function values retain their declaration environment, enabling lexical closures and recursion.

## Deliberate constraints

This is a learning and language-design foundation, not a hardened execution environment. It executes through Python and exposes built-ins. Do not run untrusted Aura programs as though they were sandboxed. There is no bytecode VM, native compiler, static type system, module loader, or stable ABI yet.

## Next architectural steps

- Separate lexer, parser, AST, and runtime modules once their interfaces stabilise.
- Introduce structured source spans and diagnostic codes.
- Define a language-level value model rather than exposing host-language types.
- Add arrays/maps and iteration with specified mutation semantics.
- Design a bytecode instruction set and VM behind the same public execution API.
- Keep compiler and interpreter conformance tests aligned.
