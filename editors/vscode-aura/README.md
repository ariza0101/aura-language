# Aura Language Support for VS Code

This is a small TextMate-based VS Code extension for Aura source files. It registers the .aura extension, syntax highlighting, comment toggling, bracket matching, automatic closing pairs, and basic brace indentation.

## Try it locally

1. Open this folder (editors/vscode-aura) in VS Code.
2. Press F5 to launch an Extension Development Host.
3. Open a .aura file in that new window.

## Package for installation

Install the VS Code Extension Manager (vsce) using the official VS Code extension packaging instructions, then run:

```bash
vsce package
```

This produces a .vsix package that can be installed using VS Code's Extensions view menu and the "Install from VSIX..." command.

## Current scope

Implemented: file registration, TextMate syntax highlighting, comments, brackets, auto-closing pairs, and basic indentation.

Not implemented: language server, completion engine, semantic diagnostics, formatter, debugger, refactoring, or runtime integration. Run Aura separately with:

```bash
python -m aura path/to/program.aura
```

The extension does not bundle Python or the Aura interpreter.
