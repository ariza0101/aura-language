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

The VM directly executes literals, names, arrays, maps, indexing, slicing,
members, unary and binary operations, built-in and Aura function calls,
closures, recursion, variable declarations and assignments, indexed
assignment, if/else, while, for-in, break, continue, and short-circuit boolean
expressions. Map identifier-key shorthand and snapshot iteration follow Aura's
interpreter behavior.

The VM also accepts imports, throw/try/catch/finally, and match/case. These
three constructs currently use a compatibility bridge to Aura's established
interpreter for their statement bodies; imported modules are likewise
executed by the interpreter. This preserves their language behavior while the
bytecode instruction model is extended. It is not a native-code compiler, and
the bridge should not be mistaken for fully independent VM execution.

The VM is experimental. The normal `aura FILE.aura` command continues to use
the established interpreter. Backend parity is tested against the interpreter
for representative programs; this does not establish complete language parity
or production readiness.
