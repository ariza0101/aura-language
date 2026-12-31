# Use Aura with any coding AI

This guide covers ChatGPT coding agents, Claude, Gemini, Copilot, Cursor, Aider, and other tools that can read project files and run terminal commands. Compatibility depends on each product's version, settings, and permissions.

## Important limitation

A repository cannot force every AI product to install a plugin or automatically load instructions. Aura provides a shared AGENTS.md plus conventions for common tools. The installer creates these files in your project; it does not install AI apps, configure accounts, or grant permissions.

## 1. Learn Aura and inspect available apps

Start with [Aura Academy](learn-aura.md) and run the seven programs in `examples/academy/`. Inspect the app directory:

```bash
python -m aura apps list
python -m aura apps show vscode
python -m aura apps show blender
```

Read [apps, plugins, and connectors](apps-plugins-connectors.md) to understand what is available and what is only planned.

## 2. Give the AI the repository

Repository: https://github.com/ariza0101/aura-language

Ask the agent:

> Read AGENTS.md, aura.json, README.md, and docs/language.md. Explain which Aura features are implemented and which are planned. Do not guess. Use the interpreter and tests as the source of truth.

## 3. Install Aura and agent instructions

Requires Python 3.10 or newer:

```bash
python -m pip install "git+https://github.com/ariza0101/aura-language.git"
aura agent install /path/to/your/project
```

## 4. Install AI instructions into a project

```bash
aura agent install /path/to/your/project
```

This installs shared and tool-specific instruction files for supported tools. Existing files are preserved. Choose formats with:

```bash
aura agent install . --tools codex,claude,cursor
aura agent list
```

Only use --force when you intentionally want to replace existing files. See [the complete agent installer guide](agent-installer.md).

## 5. Run Aura

```bash
python -m aura examples/hello.aura
python -m aura examples/collections.aura
python -m aura doctor
```

After installing the package, use the aura command instead of python -m aura if preferred.

## Aura-native skill packs

Aura includes 20 specialist skill packs authored as executable Aura source files under `aura/skillpacks/`. Discover and inspect them with:

```bash
aura skill list
aura skill show aura-language
aura skill show ai-agents --json
```

Each skill returns structured workflow and guardrail data from Aura code. These are portable guidance packs, not external tool permissions or live integrations.

## 6. Ask the AI to write Aura code

```text
Use Aura, not Python, for .aura programs.
Read docs/language.md and use only implemented syntax and built-ins.
Start with examples/collections.aura, examples/game_inventory.aura, and
examples/media_timeline.aura. These demonstrate language and data logic;
they are not a game engine or media editor.
Create a small .aura program, run it, and fix every error.
Do not claim unimplemented roadmap features work.
```

## 7. Ask the AI to implement a feature

```text
Follow AGENTS.md. Inspect the current implementation before editing.
Implement one complete feature. Add success and failure tests, a runnable
.aura example, and documentation. Run the full test suite and every relevant
validation command. Fix failures and report exact test results and limitations.
```

## 8. Use Aura in VS Code

Open the repository folder in VS Code, create a Python virtual environment, install the development dependencies, and select that environment as the Python interpreter. Recommended extensions and tasks are in .vscode.

This is a Python-based development setup. A dedicated Aura language server, syntax highlighter, debugger, and formatter are not yet implemented.

## 9. Blender, games, and creative software

Aura does not yet contain a game engine, Blender API adapter, video editor, or render pipeline. An AI may separately use installed creative tools if its environment supports them, but that does not mean Aura controls those tools.

## 10. Validate changes

Run the commands in AGENTS.md. GitHub Actions tests Python 3.10, 3.11, 3.12, and 3.13. Interpreter tests do not prove that unimplemented game, video, 3D, GPU, or AI-training features work.
