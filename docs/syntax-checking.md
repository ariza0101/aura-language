# Aura syntax checking

Use `aura check` to parse one or more Aura source files without executing them:

```bash
aura check examples/hello.aura
aura check examples/hello.aura examples/collections.aura
python -m aura check path/to/program.aura
```

The command runs the existing Aura lexer and parser and reports syntax errors with the source path and line/column information. It exits with status 0 when every file parses, and status 1 when at least one file has a syntax error or cannot be read.

**Scope:** this is a parse-only syntax check. It does not execute source code, resolve or load imported modules, perform static type checking, prove that names exist, lint style, or establish that a program will run successfully. Aura remains an experimental interpreter and is not a security sandbox.
