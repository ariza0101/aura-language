# Connect Aura to Claude, Codex, Copilot, and other coding agents

Aura ships reusable project instructions, provider-specific Agent Skills, and 45 Aura-native specialist skill packs so compatible coding agents can learn the language and apply domain workflows. This is a portable instruction pack; it does not install AI applications, change model weights, grant account access, or automatically enable external tools.

## Give an AI the repository

Share this repository URL:

`https://github.com/ariza0101/aura-language`

Ask the agent:

> Read the Aura repository before making changes. Start with AGENTS.md, README.md, docs/language.md, docs/language-specification.md, docs/learn-aura.md, aura.json, and the relevant Agent Skills under .agents/skills, .claude/skills, or .github/skills. Treat implementation and tests as the source of truth. Learn the actual Aura syntax and do not invent unsupported features. If you can access a terminal and this workspace, install the matching Aura instructions and skills with `aura agent install . --tools <provider>`. Then run the relevant tests and report what you actually verified. Never expose or commit secrets.

If the agent cannot open GitHub links, clone the repository or open it in the agent's supported GitHub/workspace integration. A link alone cannot force a provider to fetch a repository or install files; the agent and its tools must have access.

## Install skills into another project

Install Aura from GitHub:

```bash
python -m pip install "git+https://github.com/ariza0101/aura-language.git"
```

From the root of the project that should receive the instructions:

```bash
aura agent install . --tools claude
aura agent install . --tools codex
aura agent install . --tools github-copilot
```

Install all supported instruction formats and skill bundles:

```bash
aura agent install . --tools all
```

Or install selected providers together:

```bash
aura agent install . --tools claude,codex,github-copilot
```

Inspect available formats:

```bash
aura agent list
```

Existing files are preserved by default. Use `--force` only when you intentionally want Aura's templates to replace existing instruction files. Review the diff after installation because a project may already have important custom instructions.

## What gets installed

| Provider / harness | Project instructions | Skill location |
|---|---|---|
| OpenAI Codex-compatible agents | `AGENTS.md` | `.agents/skills/` |
| Anthropic Claude Code | `CLAUDE.md` | `.claude/skills/` |
| GitHub Copilot in VS Code | `.github/copilot-instructions.md` | `.github/skills/` |
| Gemini CLI | `GEMINI.md` | Shared instructions |
| Cursor | `.cursor/rules/aura.mdc` | Shared instructions |
| Aider | `.aider.conf.yml` | Shared instructions |
| Roo Code | `.roo/rules/aura.md` | Shared instructions |
| Cline | `.clinerules/01-aura.md` | Shared instructions |
| Windsurf | `.windsurf/rules/aura.md` | Shared instructions |
| Continue | `.continue/rules/aura.md` | Shared instructions |

Native skill discovery varies by product and version. The installer writes the 45 native skill packs into `.agents/skills/`, `.claude/skills/`, and `.github/skills/` for the matching providers. The same repository can carry several formats, but each agent harness decides which files it loads. Some products may require a new session, explicit skill selection, approval, or configuration.

## Aura-native skill library

Aura includes 45 specialist packs authored as executable Aura source in `aura/skillpacks/`. They cover Aura language learning, AI agents, backend and frontend development, APIs, databases, cloud, compilers, systems, networking, security, testing, accessibility, performance, data engineering, machine learning, mathematics, scientific computing, electronics, embedded systems, CAD, architecture, research, technical writing, localization, product design, games, Roblox, 3D, robotics, audio, video, streaming, visual design, and creative writing.

Discover and inspect them with:

```bash
aura skill list
aura skill list --json
aura skill show aura-language --json
aura skill show backend-development --json
```

Agents should inspect the closest matching pack before starting a task, follow its workflow and guardrails, and verify the real target tools. The packs are portable guidance, not permissions or working integrations. See [the complete skill library](ai-skill-library.md).

## Included provider-specific specialist skills

- `aura-language` — learn Aura syntax, runtime, tests, and limitations.
- `aura-roblox` — Roblox Studio, Luau, Rojo, Wally, server/client design, testing, and safe publishing practices.
- `game-development` — Roblox, Godot, Unity, Unreal, Bevy, web games, multiplayer, profiling, and release workflows.
- `blender-3d` — Blender Python API, modelling, materials, rigs, animation, Geometry Nodes, rendering, and exports.
- `media-production` — CapCut, Premiere Pro, After Effects, DaVinci Resolve, FFmpeg, OBS, audio, captions, and delivery QA.
- `visual-design` — Canva, Photoshop, Illustrator, Affinity, Figma, Krita, UI, graphics, and image workflows.
- `study-learning` — programming education, explanations, guided practice, revision, quizzes, and learning materials.
- `software-quality` — testing, debugging, code review, security, dependencies, and release engineering.
- `web-app-development` — websites, APIs, desktop/mobile applications, databases, and deployment.
- `ai-tooling` — AI agents, model APIs, local inference, evaluations, and credential safety.

These skills teach the agent how to approach a task. They do not install Blender, Roblox Studio, CapCut, Canva, game engines, SDKs, or AI models. They do not create paid subscriptions or connect accounts.

## Roblox language distinction

Roblox games use **Luau** inside Roblox Studio. Aura is a separate language. The Roblox skill deliberately teaches agents to write Luau for scripts that run in Roblox and use Aura only for standalone tooling that the current Aura runtime supports. Do not claim Roblox runs Aura code.

## Privacy and secret handling

- Never commit `.env`, API keys, passwords, tokens, session cookies, private keys, or personal data.
- Use a local secret manager or environment variables. Do not paste secrets into prompts or example files.
- Do not upload private code, assets, school work, or client data to an AI provider without permission.
- Review generated changes before accepting them. Skills are guidance, not a security boundary.
- If a secret is committed, revoke/rotate it; deleting the visible line alone may not remove it from Git history.

## Verify the installation

1. Check that the selected provider's instruction file and skill directories exist.
2. Start a fresh agent session if its harness loads skills only at session start.
3. Ask the agent to explain the current Aura execution model and show a small valid Aura program.
4. Ask it to locate the Roblox skill and explain why Roblox runtime scripts must be Luau.
5. Ask it to run the repository tests and relevant examples.
6. Review its output and verify every claimed tool action yourself.

See [VS Code's official Agent Skills guide](https://code.visualstudio.com/docs/agent-customization/agent-skills) and [supported skill locations](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference) for current Copilot and harness behaviour.
