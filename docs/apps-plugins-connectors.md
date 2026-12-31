# Aura apps, plugins, and connectors

## What exists today

Aura now includes a machine-readable integration directory and a CLI to inspect it:

```bash
python -m aura apps list
python -m aura apps list --category ai-coding-agents
python -m aura apps list --status instruction-support
python -m aura apps show blender
python -m aura apps show godot
python -m aura apps show unity
python -m aura apps show unreal-engine
python -m aura apps show vscode
python -m aura apps list --search "game engine"
python -m aura apps list --search "render"
python -m aura apps list --search "AI training"
python -m aura apps categories
```

After installing Aura, use `aura apps ...`.

The registry lives in `aura/integrations.json` and is included in the installed Python package. It currently contains **526 entries across 13 categories**, including game engines and game creation, 3D/animation/rendering, developer environments and DevOps, AI/model development, testing/security, media production, design, cloud/data, and mobile development.

The expanded directory includes 124 game-development entries, including 2D/3D engines, rendering libraries, multiplayer backends, game audio, level editors, profiling tools, asset pipelines, and a dedicated Roblox toolchain: Rojo, Wally, Aftman, Foreman, Lune, Remodel, rbx-dom, Roblox Open Cloud, roblox-ts, Luau LSP, StyLua, Selene, Darklua, TestEZ, and more. It also includes 79 video/audio and image-production entries, 35 design tools, 20 education/learning tools, and 80 developer tools. It also tracks Blender-adjacent and 3D pipeline tools, CAD, rendering, motion capture, IDEs, build systems, containers, cloud platforms, databases, API tools, local model runtimes, ML frameworks, fine-tuning tools, agent frameworks, browser testing, security scanners, video editors, compositing, streaming, and media processing.

Use `--search`, `--category`, `--kind`, and `--status` to filter it. For example: `aura apps list --category games --search roblox`, `aura apps list --category education-and-learning`, or `aura apps list --category video-and-audio`.

## Roblox development ecosystem

Aura includes discovery metadata and AI-agent skills for Roblox creators. The Roblox workflow is built around **Luau and Roblox Studio**, not Aura syntax: Roblox does not execute Aura programs. The skill explains project structure, server/client boundaries, RemoteEvent validation, DataStore reliability, profiling, Rojo/Wally toolchains, testing, publishing checks, and protection against unreviewed free-model/plugin code.

Useful discovery commands:

```bash
aura apps list --category games --search roblox
aura apps show rojo
aura apps show roblox-open-cloud
aura apps show stylua
```

The catalogue is not a claim that these tools are installed or connected. No native Roblox Studio bridge is shipped yet. See [the Roblox starter examples](../examples/roblox/README.md) and [Aura agent setup](ai-agent-setup.md).

## Portable AI agent skills

The repository now carries domain skills for Aura language work, Roblox development, multi-engine game development, Blender/3D, video/audio production, visual design, study support, software quality/security, web/application development, and AI tooling. They are stored in native locations for Codex, Claude Code, and GitHub Copilot in VS Code. Other supported agents receive project instructions and can be pointed to the same skill documentation.

Use `aura agent install . --tools all` in a project to install all supported instruction files and skills, or choose `codex`, `claude`, or `github-copilot`. See [the complete setup guide](ai-agent-setup.md). Provider support and skill discovery vary; instructions do not grant permissions, install the AI application, or create external connectors.

## Status meanings

- **workspace-support** — Aura repository files and workflows support the app, such as VS Code tasks.
- **workspace-extension** — Aura ships a local editor extension with concrete language features, but may not yet be Marketplace-published.
- **instruction-support** — Aura can generate project instructions or skills for an AI coding agent.
- **external-connector** — a separately connected provider integration may be usable by an AI agent; Aura itself does not own the connection.
- **external-tool-only** — the application can be used independently, but Aura has no bridge.
- **planned-adapter** — an integration is a design target, not working code.

A catalog entry is not an installer, plugin, connector, SDK, or proof of compatibility. Most entries are intentionally marked `planned-adapter` or `external-tool-only`; they do not imply working Aura integrations. Aura has 526 discovery records, not 526 implemented integrations.

## App directory highlights

| App / service | Current Aura status | What that means |
|---|---|---|
| VS Code | workspace-extension | .aura registration, TextMate highlighting, comments, brackets, and indentation |
| GitHub | external-connector | Use a connected GitHub tool separately |
| Claude Code | instruction-support | CLAUDE.md and Aura skill generation |
| Codex / AGENTS agents | instruction-support | AGENTS.md and reusable skill |
| Copilot / Cursor / Gemini | instruction-support | Tool-specific project instructions |
| Blender | external-tool-only | Use Blender separately; no Aura bpy bridge yet |
| Godot / Unity / Unreal | planned-adapter | No engine adapters yet |
| Bevy / Stride / O3DE / GameMaker | planned-adapter | Catalogued targets; no native adapters yet |
| DaVinci Resolve / OBS | planned-adapter | No video or streaming connector yet |
| Ollama / PyTorch / Hugging Face | external-tool-only | External AI/model tools; no Aura runtime integration yet |
| Figma | external-connector | Requires a separately connected provider integration |

The VS Code extension currently does not include a language server, semantic diagnostics, autocomplete, formatter, debugger, or refactoring. See [its setup guide](../editors/vscode-aura/README.md). Run `aura apps list` for the complete directory and `aura apps show ID` for details.

## Plugin authoring tools available now

Aura can scaffold and validate plugin and connector manifests without executing third-party code:

```bash
python -m aura plugin init ./my-plugin --id org.example.plugin --name 'My Plugin'
python -m aura plugin validate ./my-plugin/aura-plugin.json
python -m aura connector init ./my-connector --id org.example.connector --name 'My Connector'
python -m aura connector validate ./my-connector/aura-connector.json
```

See the [plugin and connector development specification](plugin-and-connector-development.md) and example manifests in `examples/plugins/` and `examples/connectors/`. The validator checks metadata, permissions, relative entry-point paths, host declarations, embedded credentials, and confirmation requirements for write operations. JSON Schemas are published under `schemas/`. Neither validates actual runtime behavior: no code is loaded, dependencies installed, or services contacted.

## Agent training and evaluation pack

Aura now includes a versioned task corpus at [training/agent_tasks.jsonl](../training/agent_tasks.jsonl), with prompts for language fundamentals, game logic, media workflows, integrations, AI-agent evaluation, debugging, refactoring, and testing. Run:

```bash
python scripts/run_agent_benchmark.py
```

The runner validates the task data and smoke-runs each unique reference example. This is a reproducible teaching/evaluation foundation, **not model-weight training and not a score of an AI model's ability**. See [the training pack guide](../training/README.md).

## Plugin architecture: proposed design

Aura does not currently load third-party plugins. The future plugin system should be explicit, versioned, reviewable, and permission-scoped.

A plugin manifest should declare:
- Unique plugin ID, display name, version, author, and license.
- Minimum Aura runtime and supported platform versions.
- Entry point and API compatibility version.
- Required permissions and external network destinations.
- Declared tools, commands, events, and configuration keys.
- Dependencies, integrity hashes, and update policy.
- Tests, documentation, and a clear uninstall path.

### Planned plugin lifecycle

1. Discover a manifest without executing plugin code.
2. Validate schema, versions, signatures/hashes, and dependencies.
3. Show the user requested permissions.
4. Enable only after explicit approval.
5. Load through a constrained adapter interface.
6. Log actions and errors; support disable and uninstall.
7. Run compatibility and security tests before release.

The current Aura interpreter is not a security sandbox. Do not implement unrestricted plugin loading with Python `exec`, dynamic imports, or arbitrary shell commands and call it secure.

## Connector architecture: proposed design

A connector links Aura projects or an AI agent to an external service, for example GitHub, Figma, cloud storage, or a model provider.

A future connector API should define:
- Authentication through the host application's secure credential store; never hard-code tokens in Aura files.
- OAuth scopes or equivalent least-privilege permissions.
- Typed request and response schemas.
- Timeouts, retries, rate limits, cancellation, and structured errors.
- Explicit user confirmation for destructive or external side-effect actions.
- Secret redaction and audit logs.
- Mock servers and integration tests.
- Provider-independent interfaces with provider-specific adapters.

MCP can be one supported transport for tool providers, but it should not be the only connector format. AI applications may also use their own native connector systems.

## App SDK and adapters

The planned SDK should provide stable interfaces for:
- File and project discovery.
- Editor and language-tool integrations.
- Process launching with explicit allowlists and user approval.
- App capability discovery and version checks.
- Import/export and non-destructive project operations.
- Structured diagnostics and test reporting.

Each adapter must have a real app version, a minimal end-to-end example, failure tests, and CI coverage where the app can be installed. A mocked API test must be labelled as mocked.

## How people and AI agents can add an integration

1. Open an issue describing the app, intended workflow, API, and supported versions.
2. Add a registry entry with honest status and limitations.
3. Write a small adapter interface and a real smoke test.
4. Add permission and credential handling before enabling actions.
5. Add documentation and a runnable example.
6. Run unit tests and app-specific integration tests.
7. Change the status from planned only after real tests pass.

## Current limitations

The app catalogue, search/filter CLI, manifest scaffolding, metadata validator, and benchmark corpus are implemented. Aura does not yet have a plugin marketplace, plugin loader, connector runtime, MCP client, app installer, universal AI API, or native Blender/game/video integration. AI providers decide whether and how they load project instructions and external connectors.
