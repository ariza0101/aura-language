# Install Aura instructions for AI coding agents

Aura provides one command that writes shared project instructions and reusable Aura language skills into a workspace. It supports common instruction-file conventions used by Codex/AGENTS-compatible tools, Claude Code, Gemini CLI, GitHub Copilot, Cursor, Aider, Roo Code, Cline, Windsurf, and Continue.

This is a workspace bootstrapper, not a plugin installer. It cannot install an AI application, change provider settings, grant terminal permissions, or force a provider to load files. Each AI product controls those capabilities.

## Install Aura

Requires Python 3.10 or newer:

```bash
python -m pip install "git+https://github.com/ariza0101/aura-language.git"
```

## Install instructions into a project

Run this from any terminal:

```bash
aura agent install /path/to/your/project
```

By default, this installs all supported instruction formats. It creates missing parent folders and preserves any existing instruction files.

To install only selected formats:

```bash
aura agent install . --tools codex,claude,cursor
aura agent install . --tools gemini,copilot
```

List supported formats:

```bash
aura agent list
```

To intentionally replace existing files:

```bash
aura agent install . --force
```

Review the generated files before using them. The installer never contacts an AI provider or sends project contents anywhere.

## Supported instruction files

| Tool convention | Generated file |
|---|---|
| Codex and AGENTS-compatible agents; ChatGPT coding agents that read AGENTS.md | AGENTS.md and .agents/skills/aura-language/SKILL.md |
| Claude Code | CLAUDE.md and .claude/skills/aura-language/SKILL.md |
| Gemini CLI | GEMINI.md |
| GitHub Copilot | .github/copilot-instructions.md |
| Cursor | .cursor/rules/aura.mdc |
| Aider | .aider.conf.yml |
| Roo Code | .roo/rules/aura.md |
| Cline | .clinerules/01-aura.md |
| Windsurf | .windsurf/rules/aura.md |
| Continue | .continue/rules/aura.md |
| LLM discovery | llms.txt |

The generated AGENTS.md is the canonical instruction document. The reusable SKILL.md files teach Aura's implemented syntax, runtime commands, examples, testing workflow, and limitations. Tool-specific files point agents back to the shared policy so the project has one engineering standard.

## Teach an agent Aura

When the agent has access to this repository, ask it to read:

1. AGENTS.md
2. aura.json
3. README.md
4. docs/language.md
5. examples/collections.aura

Then ask it to write a small .aura program, run it with `python -m aura path/to/file.aura`, and explain which features are implemented versus planned.

## Safety and compatibility notes

- The installer preserves existing files unless --force is explicitly supplied.
- It does not install or configure AI apps, models, plugins, MCP servers, or provider accounts.
- Automatic instruction discovery varies by product, version, settings, and plan. If a tool does not load its generated file automatically, add the file to that tool's project instructions or ask it to read AGENTS.md.
- The generated instructions are plain text and can be reviewed, edited, or removed like any other project files.
- Aura's current runtime remains an experimental Python-hosted tree-walking interpreter. The installer does not make planned compiler, game engine, Blender, video-editing, or AI-training features available.
