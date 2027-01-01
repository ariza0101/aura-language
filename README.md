# Aura

Aura is an experimental general-purpose programming language with a long-term ambition: a language that people and AI coding agents can use to build many kinds of software, from websites and AI applications to desktop tools, games, 3D experiences, system software, and potentially operating-system components.

> **Current status:** experimental Aura 0.1 language implemented in Python, with a tree-walking interpreter, an experimental bytecode compiler and stack VM (not yet feature-equivalent), conservative opt-in type checking, CLI/REPL, modules, tooling, and AI-agent skill packs. There is no native-code compiler, production sandbox, full standard library, language server, web/desktop framework, game engine, 3D editor, mobile stack, or operating-system toolchain yet; those remain roadmap goals.

## Try the current foundation

Requires Python 3.10 or newer.

```bash
python -m aura examples/hello.aura
python -m aura examples/collections.aura
python -m aura doctor
python -m aura check examples/hello.aura
python -m aura test
python -m aura
```

## Current language foundation

The discovery catalogue now tracks **526 external tools across 13 categories**, including **124 game-development tools**, **79 media/audio/image tools**, and a new education-and-learning category. These are discovery records, not 526 working Aura integrations; check each entry's status before relying on it.

- Variables with optional `number`, `string`, `bool`, `nil`, `array`, `map`, or `any` annotations (checked by `aura check`), numbers, strings, booleans, nil, arrays, maps, indexed reads/writes, map-key deletion, and array/string slicing
- Arithmetic, comparisons, boolean operators, and runtime `assert(condition[, message])` checks
- If/elif/else and match/case, while and for-in loops, break/continue, functions, recursion, closures, and basic try/catch/finally exception handling
- File-based module imports with isolated namespaces, relative resolution, caching, and circular-import detection
- Semicolon or newline statement separators; numeric, collection, and string built-ins including `enumerate`, `zip`, `sorted`, and `reversed`; command-line runner, interactive shell, and parse-only `aura check`

## Aura-native testing

Aura includes a small script-based test runner. Put trusted `.aura` test files in `aura_tests/` and run `python -m aura test`. Each file runs in a fresh interpreter and can use `assert(condition[, message])`. See [Aura-native testing](docs/testing.md).

## AI coding agents and specialist skills

Give an AI coding agent this repository URL and ask it to read `AGENTS.md`, the formal language specification, and the skill for the task. Aura includes reusable skills for Aura itself, Roblox/Luau, game development, Blender, media editing, visual design, studying, software quality, web apps, and AI tooling.

Install provider-specific instructions and skills into a project:

```bash
python -m pip install "git+https://github.com/ariza0101/aura-language.git"
aura agent install . --tools claude
aura agent install . --tools codex
aura agent install . --tools github-copilot
# Or install every supported format:
aura agent install . --tools all
```

The installer preserves existing files unless `--force` is specified. Skills guide compatible agents; they do not install AI apps, grant permissions, or activate external integrations. See [AI agent setup](docs/ai-agent-setup.md).

## Roblox development starter

Aura includes a tested-in-CI **static starter project** for Roblox creators under [examples/roblox](examples/roblox/README.md). Roblox runtime scripts use Luau in Roblox Studio, not Aura. The repository includes a Roblox-specific AI skill and a discovery catalogue of Roblox tools, but it does not yet ship a live Studio bridge.

## The complete vision

- **AI-first development:** a machine-readable language specification, structured diagnostics, Aura Agent Interface, coding-agent evaluation, and tools to inspect, build, test, debug, and preview projects.
- **Aura AI:** hosted and local model adapters, multimodal APIs, streaming, tool calling, retrieval, and safe agent orchestration.
- **Web and cloud:** complete frontend/backend applications, databases, real-time systems, browser testing, and deployment.
- **Desktop software:** cross-platform native apps, professional creative tools, developer tools, business software, and system utilities.
- **Operating systems:** a low-level systems subset, kernel and driver experiments, services, utilities, and desktop environment exploration.
- **Creative production:** professional video, photo, audio, motion graphics, compositing, 3D, animation, CAD, media pipelines, screenwriting, storyboards, film production, virtual production, VFX, sound, colour, finishing, live streaming, photography, advanced simulation, motion capture, XR, graphic design, publishing, product visualisation, architecture, BIM, engineering, manufacturing, 3D printing, music production, podcasts, 2D animation, interactive storytelling, GIS, educational media, professional video editing, automated clipping, gameplay replay, live streaming, multicamera broadcast, and creator publishing, and AI-assisted non-destructive editing.
- **Games and 3D:** rendering, physics, animation, inverse kinematics, asset pipelines, multiplayer, creator tools, and modding.
- **Mobile:** iOS and Android integrations, responsive apps, sensors, offline storage, and notifications.
- **Data and science:** numerical computing, analytics, visualisation, machine learning, and simulation.
- **Robotics and embedded:** device interfaces, real-time profiles, sensors, actuators, and simulation.
- **Native performance:** bytecode VM, native compiler, optimisation, concurrency, SIMD, GPU integration, and cross-platform builds.
- **Security and accessibility:** safe defaults, permission systems, dependency integrity, testing, assistive technology, and localisation.

## Detailed specifications

- [Local-first package manager](docs/package-manager.md)
- [Parse-only syntax checking](docs/syntax-checking.md)
- [Aura source formatter](docs/formatting.md)
- [Aura source linter](docs/linting.md)

- [AI-first language and agent ecosystem](docs/ai-first-ecosystem.md)
- [AI agent installation and specialist skills](docs/ai-agent-setup.md)
- [Complete Aura-native AI skill library](docs/ai-skill-library.md)
- [Roblox Luau starter project](examples/roblox/README.md)
- [Aura agent training and evaluation pack](training/README.md)
- [Web application platform](docs/web-platform.md)
- [Games, 3D, animation, and modding](docs/game-3d-animation-modelling.md)
- [Desktop software and operating systems](docs/software-and-operating-systems.md)
- [Expanded computing domains](docs/expanded-computing-domains.md)
- [Creative editing and production suite](docs/creative-editing-and-production-suite.md)
- [Film, television, and cinematic production](docs/film-and-tv-production.md)
- [Advanced effects, sound design, and 3D creation](docs/advanced-effects-sound-and-3d.md)
- [Live production, photography, simulation, XR, and publishing](docs/live-photo-simulation-xr-publishing.md)
- [Engineering, manufacturing, music, animation, and learning](docs/engineering-music-animation-and-learning.md)
- [Games, video editing, clipping, and streaming](docs/games-video-editing-clipping-streaming.md)
- [Creator studio and media operations](docs/creator-studio-and-media-operations.md)
- [Engineering principles and quality gates](docs/engineering-principles-and-quality.md)
- [Media, games, film, AI training, and QA](docs/media-game-film-ai-training-and-qa.md)
- [Language reference](docs/language.md)
- [Current formal language specification](docs/language-specification.md)
- [Legal and release policy](docs/legal-and-release-policy.md)
- [Security policy](SECURITY.md)
- [Third-party notices](THIRD_PARTY_NOTICES.md)
- [Trademark policy](TRADEMARKS.md)
- [Contributor code of conduct](CODE_OF_CONDUCT.md)
- [Support policy](SUPPORT.md)
- [Collections example](examples/collections.aura)
- [Module imports example](examples/modules/main.aura)
- [Array and string slicing example](examples/slicing.aura)
- [Game inventory example](examples/game_inventory.aura)
- [Media timeline example](examples/media_timeline.aura)
- [Architecture](docs/architecture.md)
- [Master roadmap](ROADMAP.md)
- [Learn Aura: beginner-to-advanced Academy](docs/learn-aura.md) (12 runnable lessons)
- [Apps, plugins, connectors, and SDK architecture](docs/apps-plugins-connectors.md)
- [Plugin and connector developer guide](docs/plugin-and-connector-development.md)
- [Plugin manifest JSON Schema](schemas/aura-plugin.schema.json)
- [Connector manifest JSON Schema](schemas/aura-connector.schema.json)
- [AI agent quickstart](docs/ai-agent-quickstart.md)
- [One-command AI agent installer](docs/agent-installer.md)
- [Quality and test policy](docs/quality-and-test-policy.md)
- [Blender integration status](docs/blender-integration-status.md)

## Aura packages

Aura includes a local-first package manager foundation for creating, validating, locking, and installing local path dependencies:

```bash
python -m aura package init ./my-library --id org.example.library --name "My Library"
python -m aura package validate ./my-library/aura-package.json
python -m aura package lock .
python -m aura package install .
```

The lockfile records package versions, manifest hashes, and deterministic source-tree hashes. Symlinked package sources are rejected. Remote registries, downloads, signing, and automatic module-path integration are not implemented yet. See [the package manager guide](docs/package-manager.md).

## Aura-native AI skills

The built-in specialist skill packs are executable Aura source under `aura/skillpacks/`. Discover them with:

```bash
python -m aura skill list
python -m aura skill show aura-language
python -m aura skill show ai-agents --json
```

These 45 Aura-authored skill packs provide structured workflows and guardrails for people and coding agents. They are guidance data, not live external integrations or permission grants.

## Learn Aura

Start with the [Aura Academy](docs/learn-aura.md), then run the twelve beginner lessons in `examples/academy/`.

## Explore apps and integrations

```bash
python -m aura apps list
python -m aura apps show blender
python -m aura apps list --search video
python -m aura apps categories
python -m aura apps list --search blender --json

# Create and validate integration manifests
python -m aura plugin init ./my-plugin --id org.example.plugin --name 'My Plugin'
python -m aura plugin validate ./my-plugin/aura-plugin.json
python -m aura plugin run ./my-plugin/aura-plugin.json
python -m aura plugin run ./my-plugin/aura-plugin.json
python -m aura connector init ./my-connector --id org.example.connector --name 'My Connector'
python -m aura connector validate ./my-connector/aura-connector.json
```

The directory contains 526 entries across 13 categories and distinguishes workspace support, AI-agent instructions, external tools, external connectors, and planned adapters. It does not install external apps or imply that a connector is implemented. Aura plugins now use Aura source entry points and can be run with `aura plugin run`; this is not a permission-enforced sandbox. See [apps, plugins, and connectors](docs/apps-plugins-connectors.md).

## Use Aura with coding AIs

Aura includes instructions for Codex/AGENTS, Claude, Gemini, GitHub Copilot, Cursor, Aider, Roo Code, Cline, Windsurf, and Continue. Start with [AGENTS.md](AGENTS.md), [llms.txt](llms.txt), the [AI agent quickstart](docs/ai-agent-quickstart.md), or the machine-readable [aura.json manifest](aura.json). Tool-specific rules are included where supported.

No repository can force every AI product to read its instructions automatically. If your agent does not load `AGENTS.md`, ask it to read that file first.

Install Aura from GitHub:

```bash
python -m pip install "git+https://github.com/ariza0101/aura-language.git"
```

Install project instructions and reusable Aura language skills for supported AI coding tools:

```bash
aura agent install /path/to/your/project
```

This creates shared AGENTS.md, tool-specific instruction files, and reusable SKILL.md guides while preserving existing files. It does not install AI apps or force providers to load instructions. See [the agent installer guide](docs/agent-installer.md).

## Agent training and evaluation

Aura includes a versioned coding-agent task corpus and a runner that validates its records and executes the linked Aura examples:

```bash
python scripts/run_agent_benchmark.py
```

This tests the language examples and corpus integrity; it does not fine-tune or train model weights. See [training/README.md](training/README.md).

## VS Code

A small VS Code language extension now registers .aura files and provides TextMate syntax highlighting, comment toggling, bracket matching, and basic indentation. See [Aura Language Support for VS Code](editors/vscode-aura/README.md). Open this repository folder in VS Code. The `.vscode` folder provides recommended extensions, Python test discovery, and tasks for installing dependencies, running tests, launching the example, and validating the project. This is a Python-based development setup; a dedicated Aura language server, syntax highlighter, and debugger are not yet implemented.

## External creative tools

Aura does not yet integrate with Blender or ship a game engine or video editor. See the [Blender integration status](docs/blender-integration-status.md) before treating Blender workflows as available.

## Project policies and legal hygiene

Aura is currently distributed under the MIT License (`LICENSE`). Read [legal and release policy](docs/legal-and-release-policy.md), [security policy](SECURITY.md), [third-party notices](THIRD_PARTY_NOTICES.md), and [trademark policy](TRADEMARKS.md). These documents improve project hygiene but are not legal advice or a guarantee against claims. The Aura name has not undergone trademark clearance.

## Development

```bash
python -m pip install -e ".[dev]"
python -m pytest -q
python -m aura examples/hello.aura
```

A planned capability is not considered implemented until working code, tests, documentation, and examples exist. Performance and production-readiness claims require reproducible evidence.

## License

MIT. See [LICENSE](LICENSE).
