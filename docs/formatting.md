# Aura source formatter

Use the formatter to normalize leading indentation while preserving Aura tokens,
comments, blank lines, and inline spacing:

```bash
aura fmt examples/hello.aura
aura fmt --check examples/hello.aura
python -m aura fmt path/to/program.aura
```

The first command formats files in place. `--check` performs no writes and
returns a non-zero exit status if any file would change, making it suitable for
CI and pre-commit checks.

The formatter validates each file with Aura's lexer and parser before writing.
Invalid source is never rewritten. The initial formatter intentionally limits
itself to indentation: it does not rearrange expressions, change quote styles,
or normalize spaces inside statements. Its output is idempotent.

Indentation is based on braces, including multiline map literals. Braces inside
quoted strings and comments do not affect indentation. The formatter does not
claim to be a full style linter or automatic semantic fixer.
