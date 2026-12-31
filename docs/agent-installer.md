# Install Aura instructions for AI coding agents

Aura provides one command that writes shared project instructions and reusable domain skills into a workspace. Skills cover Aura, Roblox/Luau, game development, Blender/3D, media editing, visual design, study support, software quality, web applications, and AI tooling. It supports common instruction-file conventions used by Codex/AGENTS-compatible tools, Claude Code, Gemini CLI, GitHub Copilot, Cursor, Aider, Roo Code, Cline, Windsurf, and Continue.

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
aura agent install . --tools codex,claude,github-copilot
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
| Codex and AGENTS-compatible agents | AGENTS.md and all skills in .agents/skills/ |
| ChatGPT coding agents that read AGENTS.md | AGENTS.md and .agents/skills/ when supported |
| Claude Code | CLAUDE.md and all skills in .claude/skills/ |
| Gemini CLI | GEMINI.md |
| GitHub Copilot in VS Code | .github/copilot-instructions.md and all skills in .github/skills/ |
| Cursor | .cursor/rules/aura.mdc |
| Aider | .aider.conf.yml |
| Roo Code | .roo/rules/aura.md |
| Cline | .clinerules/01-aura.md |
| Windsurf | .windsurf/rules/aura.md |
| Continue | .continue/rules/aura.md |
| LLM discovery | llms.txt |

The generated AGENTS.md is the canonical instruction document. The reusable SKILL.md files teach Aura's implemented syntax and provide specialist workflows for Roblox/Luau, game engines, Blender, video/audio, design, studying, application development, AI tooling, testing, and security. The Roblox skill explicitly distinguishes Luau scripts from Aura programs. Tool-specific files point agents back to the shared policy so the project has one engineering standard.

## Aura-native skills

The repository includes 20 built-in skill packs written in Aura itself, not Python or JavaScript. Run `aura skill list` to discover them and `aura skill show SKILL_ID` to read a workflow. They cover language engineering, AI agents, plugin development, games, Roblox, video, streaming, 3D, web, desktop, mobile, data science, automation, security, testing, DevOps, learning, UI, audio, and robotics.

## Teach an agent Aura

When the agent has access to this repository, ask it to read:

1. AGENTS.md
2. aura.json
3. README.md
4. docs/language.md and docs/language-specification.md
5. docs/learn-aura.md
6. The relevant skill under .agents/skills, .claude/skills, or .github/skills
7. examples/collections.aura

Then ask it to write a small .aura program, run it with `python -m aura path/to/file.aura`, and explain which features are implemented versus planned.

## Safety and compatibility notes

- The installer preserves existing files unless --force is explicitly supplied.
- It does not install or configure AI apps, models, plugins, MCP servers, or provider accounts.
- Skills do not grant tool permissions or guarantee that every AI harness loads them automatically. Start a new session or point the provider to its supported skill folder when needed.
- Never commit .env files, tokens, passwords, session cookies, private keys, or private user data.
- Automatic instruction discovery varies by product, version, settings, and plan. If a tool does not load its generated file automatically, add the file to that tool's project instructions or ask it to read AGENTS.md.
- The generated instructions are plain text and can be reviewed, edited, or removed like any other project files.
- Aura's current runtime remains an experimental Python-hosted tree-walking interpreter. Roblox games run Luau in Roblox Studio, not Aura. The installer does not make planned compiler, game engine, Blender, video-editing, or AI-training features available. See [the full provider setup guide](ai-agent-setup.md).
