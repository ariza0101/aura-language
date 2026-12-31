# Aura apps, plugins, and connectors

## What exists today

Aura now includes a machine-readable integration directory and a CLI to inspect it:

```bash
python -m aura apps list
python -m aura apps list --category ai-coding-agents
python -m aura apps list --status instruction-support
python -m aura apps show blender
python -m aura apps show vscode
python -m aura apps list --search blender
python -m aura apps list --category video-and-audio
python -m aura apps categories
python -m aura apps list --search blender --json
python -m aura apps show blender --json
```

After installing Aura, use `aura apps ...`.

The registry lives in `aura/integrations.json` and is included in the installed Python package. It records each entry's type, category, status, capabilities, limitations, and documentation pointer. The catalogue currently contains 209 entries spanning developer tools, AI coding agents, games, 3D and animation, video and audio, design, and cloud/data services. Use `--search`, `--category`, `--kind`, and `--status` to filter it.

## Status meanings

- **workspace-support** — Aura repository files and workflows support the app, such as VS Code tasks.
- **workspace-extension** — Aura ships a local editor extension with concrete language features, but may not yet be Marketplace-published.
- **instruction-support** — Aura can generate project instructions or skills for an AI coding agent.
- **external-connector** — a separately connected provider integration may be usable by an AI agent; Aura itself does not own the connection.
- **external-tool-only** — the application can be used independently, but Aura has no bridge.
- **planned-adapter** — an integration is a design target, not working code.

A catalog entry is not an installer, plugin, connector, SDK, or proof of compatibility.

## App directory highlights

| App / service | Current Aura status | What that means |
|---|---|---|
| VS Code | workspace-extension | .aura file registration, TextMate syntax highlighting, comments, brackets, and indentation via editors/vscode-aura |
| GitHub | external-connector | Use a connected GitHub tool separately |
| Claude Code | instruction-support | CLAUDE.md and Aura skill generation |
| Codex / AGENTS agents | instruction-support | AGENTS.md and reusable skill |
| Copilot / Cursor / Gemini | instruction-support | Tool-specific project instructions |
| Blender | external-tool-only | Use Blender separately; no Aura bridge yet |
| Godot / Unity / Unreal | planned-adapter | No game-engine adapter yet |
| DaVinci Resolve / OBS | planned-adapter | No video or streaming connector yet |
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

See the [plugin and connector development specification](plugin-and-connector-development.md) and example manifests in `examples/plugins/` and `examples/connectors/`. The validator checks metadata, permissions, relative entry-point paths, host declarations, embedded credentials, and confirmation requirements for write operations. JSON Schemas are published under `schemas/`. The app CLI supports JSON output for agents. Neither validates actual runtime behavior: no code is loaded, dependencies installed, or services contacted.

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

The app catalogue, search/filter CLI, manifest scaffolding, and metadata validator are implemented. Aura does not yet have a plugin marketplace, plugin loader, connector runtime, MCP client, app installer, universal AI API, or native Blender/game/video integration. AI providers decide whether and how they load project instructions and external connectors.
