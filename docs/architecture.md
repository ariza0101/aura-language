# Aura architecture and implementation status

## Current execution pipeline

1. The lexer converts source text into tokens and records line/column positions.
2. The recursive-descent / precedence-climbing parser builds the language's internal syntax tree.
3. The tree-walking interpreter evaluates statements and expressions in nested environments.
4. The bytecode compiler translates its explicitly supported syntax subset into stack instructions.
5. The verified stack virtual machine executes that bytecode subset; it is not yet feature-equivalent to the tree-walking interpreter.
6. The command-line entry point loads UTF-8 source files or starts an interactive shell.

## Runtime model

The current interpreter is implemented in Python. Aura numbers use Python integers and floats; strings use Python strings; booleans use Python booleans; nil uses None; arrays and maps use Python lists and dictionaries. Environments store bindings and parent links. User functions retain their declaration environment, enabling lexical closures and recursion in interpreter mode.

This host-backed value representation is an implementation detail, not a stable ABI or a promise of cross-backend equivalence.

## Static analysis

Aura includes a conservative, opt-in static type checker. It infers a limited set of local types and rejects contradictions it can prove. Unknown types are intentionally accepted rather than guessed. This is not yet a complete sound gradual type system, generic type system, or runtime type enforcement layer.

## Diagnostics

AuraError.to_dict() exposes a structured diagnostic with a stable code, phase, message, source, line, and column fields. Lexer and parser diagnostics carry line/column locations. File execution attaches the canonical source-file path to errors raised while executing that file. Full source spans, expression-level runtime locations, and function call traces remain future work.

## Deliberate constraints

Aura is an experimental language foundation, not a hardened execution environment. The interpreter executes through Python and exposes host-backed values and built-ins. Do not execute untrusted Aura programs as though they were sandboxed. The current bytecode VM supports only a documented subset; it does not yet implement all interpreter features, a portable bytecode file format, or a stable cross-version instruction ABI.

There is no production native compiler, optimising backend, ownership/borrowing model, garbage-collected language-level heap, stable FFI, async runtime, or GPU execution backend yet.

## Next architectural steps

- Expand source spans through AST nodes and runtime evaluation, including function call traces.
- Define a language-level value model and equality/ordering semantics independent of Python.
- Reach interpreter/VM feature parity and add a portable bytecode format.
- Specify memory ownership, allocation, collection, and safe foreign-function boundaries.
- Build a native compiler only after language semantics and conformance tests are stable.
- Add async/concurrency primitives behind a defined scheduler and memory model.
- Keep interpreter, VM, type checker, documentation, and conformance tests aligned.
