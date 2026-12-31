# Use Aura with any coding AI

This guide is for ChatGPT, Claude, Gemini, Copilot, Cursor, Aider, local agents, and other coding tools. Compatibility depends on whether the product can read repository files and run terminal commands.

## Important: instruction files are guidance, not a universal switch

No repository can force every AI product to automatically load its instructions. This repository provides a canonical guide plus tool-specific conventions for Codex/AGENTS, Claude, Gemini, GitHub Copilot, Cursor, Aider, Roo Code, Cline, Windsurf, and Continue. If your AI does not automatically read its tool-specific file or `AGENTS.md`, attach `AGENTS.md` or tell the AI to read it before coding. The root `llms.txt` is a compact machine-readable project overview.

## 1. Give the AI the repository

Repository URL: https://github.com/ariza0101/aura-language

Ask the agent:

> Read AGENTS.md, aura.json, README.md, and docs/language.md. Tell me which Aura features are implemented and which are planned. Do not guess. Use the current interpreter and tests as the source of truth.

## Supported agent instruction locations

- Codex and compatible agents: `AGENTS.md`
- Claude Code: `CLAUDE.md`
- Gemini CLI: `GEMINI.md`
- GitHub Copilot: `.github/copilot-instructions.md`
- Cursor: `.cursor/rules/aura.mdc`
- Aider: `.aider.conf.yml`
- Roo Code: `.roo/rules/aura.md`
- Cline: `.clinerules/01-aura.md`
- Windsurf: `.windsurf/rules/aura.md`
- Continue: `.continue/rules/aura.md`

These files provide project context; they do not install Aura into the AI provider itself or guarantee automatic loading in every product or plan.

## 2. Install Aura

From a terminal with Python 3.10 or newer:

```bash
python -m pip install "git+https://github.com/ariza0101/aura-language.git"
```

Or clone the repository and install its development dependencies:

```bash
git clone https://github.com/ariza0101/aura-language.git
cd aura-language
python -m pip install -e ".[dev]"
```

## 3. Install instructions into your AI workspace

After installing Aura, run:

```bash
aura agent install /path/to/your/project
```

This writes AGENTS.md and supported tool-specific instruction files. Existing files are preserved. Choose selected tools with --tools codex,claude,cursor or list them with aura agent list. Use --force only when you intend to replace existing files. See [the complete installer guide](agent-installer.md).

## 4. Run Aura

```bash
python -m aura examples/hello.aura
```

After installation, the command-line entry point is:

```bash
aura examples/hello.aura
```

Start the interactive shell with `python -m aura` or `aura`.

## 5. Ask the AI to write Aura code

```text
Use the Aura language in this repository, not Python or another language.
Read docs/language.md first. Only use syntax and built-ins that are implemented.
Start with examples/collections.aura, examples/game_inventory.aura, and
examples/media_timeline.aura. These teach the language and data logic; they are
not a game engine or media editor. Create a small Aura program, run it with python -m aura, add a test if you are
changing the language implementation, and fix every failure. Do not claim
unimplemented features work.
```

## 6. Ask the AI to implement a feature

```text
Follow AGENTS.md. Inspect the current implementation before editing.
Implement one complete feature in Aura. Add success and failure tests, a
runnable .aura example, and documentation. Run every validation command in
AGENTS.md after the change. Fix failures and report the exact test count,
commands, and limitations.
```

## 7. Use Aura in VS Code

Open the repository folder in VS Code. Create a Python virtual environment, install `-e ".[dev]"`, and select that environment as the Python interpreter. Recommended extensions are listed in `.vscode/extensions.json`. Use the tasks in the VS Code task runner to install dependencies, run tests, run the example, and validate the project.

The current editor setup provides Python support for the interpreter and Aura source-file workflows. It does not yet provide a dedicated Aura language server, syntax highlighting extension, debugger, or formatter.

## 8. Blender, games, and creative software

Aura does not yet contain a game engine, Blender API adapter, video editor, or render pipeline. An AI may use Blender or other installed tools separately, but that is not the same as Aura controlling them. Do not mark these integrations complete until an actual adapter and automated integration tests exist.

## 9. Validate changes

Use the complete commands in `AGENTS.md`. GitHub Actions also tests the project across Python 3.10, 3.11, 3.12, and 3.13. A green interpreter test suite does not prove unimplemented game, video, 3D, GPU, or AI-training features work.
