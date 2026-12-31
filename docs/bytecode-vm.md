# Aura bytecode virtual machine

Aura includes an experimental stack-based bytecode backend. Run a source file
through it with:

```sh
aura vm examples/hello.aura
```

The backend parses Aura source, compiles supported AST nodes to explicit
instructions, verifies opcode names and jump destinations, and executes the
instructions on a stack VM. Use `compile_source(source)` to inspect a
`Bytecode` object and `Bytecode.disassemble()` to view its instructions.

The current VM supports literals, names, arrays, maps, indexing, slicing,
members, unary and binary operations, built-in and Aura function calls, closures, recursion, variable declarations
and assignments, indexed assignment, if/else, while, for-in, break, continue,
and short-circuit boolean expressions. Map identifier-key shorthand and
snapshot iteration follow Aura's interpreter behavior.

Function declarations/calls, imports, exceptions, match, and native code
generation are not yet implemented in this backend. The VM reports a compile
error for unsupported constructs; it never silently switches to the
tree-walking interpreter. The normal `aura FILE.aura` command continues to
use the established interpreter.
