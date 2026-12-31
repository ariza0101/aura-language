# Changelog

## 0.1.0 — Initial foundation

- Added Aura lexer, parser, and tree-walking interpreter.
- Added variables, expressions, conditionals, loops, functions, and built-ins.
- Added CLI runner and interactive shell.
- Added language reference, example program, test suite, and GitHub Actions CI.
- Documented the distinction between current functionality and long-term roadmap goals.


## Unreleased

- Add `aura agent install` to bootstrap shared Aura instructions for supported AI coding tools.
- Add `aura agent list` and safe preservation of existing agent instruction files.
- Add automated tests for agent workspace installation.

- Added `for name in iterable` loops for strings and iterable built-in values.
- Added `break` and `continue` loop-control statements.
- Enabled semicolons as statement separators.
- Added clear errors for `return`, `break`, and `continue` used outside valid contexts.
- Expanded tests for iteration, loop control, invalid loop inputs, and semicolon-separated statements.
