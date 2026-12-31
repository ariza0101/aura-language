# Aura syntax checking

Use `aura check` to parse one or more Aura source files without executing them:

```bash
aura check examples/hello.aura
aura check examples/hello.aura examples/collections.aura
python -m aura check path/to/program.aura
```

To check source piped from another program or editor, use `-` as the input path:

```bash
cat examples/hello.aura | aura check -
printf 'let answer = 40 + 2\n' | aura check --json -
```

Standard input can be specified once per command. The checker reads it to EOF and parses it without evaluating the source. For editor buffers, use the public Python API `check_source(source, source_name="<stdin>")` to retain a useful source label in diagnostics.

The command runs the existing Aura lexer and parser and reports syntax errors with the source path and line/column information. It exits with status 0 when every input parses, and status 1 when at least one input has a syntax error or cannot be read.

## Machine-readable diagnostics

Use `--json` when integrating Aura with editors, CI systems, or other tools:

```bash
aura check --json examples/hello.aura examples/invalid.aura
```

The command emits one JSON object with a `files` array. Each file result contains its original `file` path, an `ok` boolean, and a `diagnostics` array. Each diagnostic uses Aura's stable fields: `code`, `phase`, `message`, `source`, `line`, and `column`. Successful inputs have an empty diagnostics array. Read failures are reported with phase `io`; parse failures preserve the lexer/parser diagnostic code and location. For standard input, the result's file is `-` and the diagnostic source is `<stdin>`. The process exit status remains 0 for an all-successful run and 1 if any input fails.

## Scope

This is a parse-only syntax check. It does not execute source code, resolve or load imported modules, perform static type checking, prove that names exist, lint style, or establish that a program will run successfully. Aura remains an experimental interpreter and is not a security sandbox.
