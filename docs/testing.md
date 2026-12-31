# Aura-native testing

Aura's built-in 'assert(condition[, message])' can check program assumptions. The 'aura test' command runs '.aura' test scripts and reports one result per file.

## Create a test suite

The default test directory is 'aura_tests/':

```text
aura_tests/
  test_core.aura
  test_collections.aura
```

Run it with:

```bash
aura test
```

You can also pass one or more files or directories:

```bash
aura test aura_tests/test_core.aura
aura test ./aura_tests ./examples/custom-checks.aura
```

Each file runs in a fresh interpreter, so global variables do not leak between test files. Directories are searched recursively for '.aura' files. The command exits with code 0 when all files pass, 1 when one or more files fail, and 2 when test paths cannot be discovered.

## Scope and safety

This is a lightweight script runner, not a full test framework. It does not yet provide test discovery decorators, fixtures, mocking, coverage, property testing, parallel execution, or snapshot assertions. Test scripts execute Aura source and are not sandboxed; only run trusted files.