# Aura source linting

Run the linter to check common source-formatting problems without executing
Aura code:

\`\`\`bash
aura lint examples/hello.aura
aura lint --fix path/to/program.aura
python -m aura lint examples/hello.aura
\`\`\`

The linter reports stable diagnostic codes:

- \`AURA4001\`: trailing whitespace.
- \`AURA4002\`: tabs in leading indentation.
- \`AURA4003\`: indentation not divisible by four spaces.
- \`AURA4004\`: line longer than 100 characters.
- \`AURA4005\`: missing final newline.

The initial \`--fix\` mode is deliberately conservative: it trims trailing
whitespace and adds a final newline. It does not rewrite indentation, split
long lines, alter expressions, or modify string contents. Linting does not
execute source and is not a static type checker.
