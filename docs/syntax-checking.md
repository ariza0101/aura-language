# Aura syntax checking

Use `aura check` to parse one or more Aura source files without executing them:

```bash
aura check examples/hello.aura
aura check examples/hello.aura examples/collections.aura
aura check --types examples/hello.aura
python -m aura check path/to/program.aura
```

To check source piped from another program or editor, use `-` as the input path:

```bash
cat examples/hello.aura | aura check -
printf 'let answer = 40 + 2\n' | aura check --json -
```

Standard input can be specified once per command. The checker reads it to EOF and parses it without evaluating the source. For editor buffers, use the public Python API `check_source(source, source_name="<stdin>")` to retain a useful source label in diagnostics.

The command runs the existing Aura lexer and parser and reports syntax errors with the source path and line/column information. Add `--types` to run Aura's conservative static type inference as well, without executing source code: It exits with status 0 when every input parses, and status 1 when at least one input has a syntax error or cannot be read.

## Machine-readable diagnostics

Use `--json` when integrating Aura with editors, CI systems, or other tools:

```bash
aura check --json examples/hello.aura examples/invalid.aura
```

The command emits one JSON object with a `files` array. Each file result contains its original `file` path, an `ok` boolean, and a `diagnostics` array. Each diagnostic uses Aura's stable fields: `code`, `phase`, `message`, `source`, `line`, and `column`. Successful inputs have an empty diagnostics array. Read failures are reported with phase `io`; parse failures preserve the lexer/parser diagnostic code and location. For standard input, the result's file is `-` and the diagnostic source is `<stdin>`. The process exit status remains 0 for an all-successful run and 1 if any input fails.

## Conservative static type checking

`aura check --types FILE.aura` performs parse checking followed by a static inference pass. The first checker recognises literal types, local variable bindings, arrays, maps, arithmetic and comparison operators, indexes, slices, loops, and common built-in return types. It reports contradictions that can be proven from known types, such as adding a number to a string, using a string as an array index, or storing a string in an inferred numeric array. Diagnostics use code `AURA4001` and phase `type`.

Aura remains dynamically typed: values whose types cannot be established statically are treated as unknown and are not rejected merely for being unknown. Function parameters and complex module members are currently dynamic. This is an initial conservative inference checker, not a complete type system, generic/trait checker, or proof of runtime correctness. The checker never executes the source.

## Scope

Without `--types`, this is a parse-only syntax check. With `--types`, it also performs the documented conservative inference pass. Neither mode executes source code, resolves or loads imported modules, proves that names exist, lints style, or establishes that a program will run successfully. Aura remains an experimental interpreter and is not a security sandbox.
