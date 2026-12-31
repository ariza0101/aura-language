# Instructions for AI coding agents working in Aura

Read this file first, then `README.md`, `aura.json`, `docs/language.md`, and `docs/language-specification.md`. `docs/learn-aura.md`, `docs/ai-agent-setup.md`, and `docs/apps-plugins-connectors.md` when relevant. Load the matching specialist skill from `.agents/skills/`, `.claude/skills/`, or `.github/skills/` before domain work. For licensing, contributions, security, or releases, read `docs/legal-and-release-policy.md`, `LICENSE`, and the relevant root policy files.

## Non-negotiable workflow

1. Inspect the current repository and the exact feature status before making claims.
2. Treat the checked-in implementation as the source of truth. Roadmaps and design documents describe plans, not working features.
3. Make the smallest complete change that solves the task.
4. Every code change must include relevant automated tests, a runnable example when it adds user-facing syntax/API, and updated documentation.
5. Run the full validation commands below after every change, even a one-line change.
6. If a test fails, reproduce it, identify the root cause, fix it, and rerun the full suite. Never hide, skip, or weaken a failing test just to get a green build.
7. Do not claim a test passed unless you actually ran it and observed the result.
8. Report changed files, exact commands, test totals, supported platforms, and known limitations.

## Current implementation reality

Aura is currently an early Python-hosted tree-walking interpreter. The current syntax and built-ins are documented in `docs/language.md` and specified in `docs/language-specification.md`. Read both before writing or changing Aura code. It is not yet a native compiler, bytecode VM, sandbox, game engine, video editor, 3D editor, AI model trainer, operating system, or replacement for VS Code, Blender, Unreal, Unity, DaVinci Resolve, or other established applications.

Never pretend an unimplemented roadmap item works. If a task depends on a missing capability, explain the gap and either implement a real minimal vertical slice or clearly mark the work as planned.

## Setup

Requires Python 3.10 or newer.

```bash
python -m venv .venv
# Activate the virtual environment using your platform's instructions.
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
```

To install directly from the public Git repository:

```bash
python -m pip install "git+https://github.com/ariza0101/aura-language.git"
```

## Required validation after every change

```bash
python -m compileall -q aura tests
python -m pip check
python -m pytest -q
python -m aura --help
python -m aura doctor
python -m aura apps list
python -m aura apps show blender
python -m aura apps list --search blender --json
python -m aura apps categories
python -m aura plugin validate examples/plugins/greeter/aura-plugin.json
python -m aura connector validate examples/connectors/status/aura-connector.json
python -m aura --version
aura agent list
python -m aura examples/hello.aura
python -m aura examples/collections.aura
python -m aura examples/modules/main.aura
python -m aura examples/game_inventory.aura
python -m aura examples/media_timeline.aura
for lesson in examples/academy/*.aura; do python -m aura "$lesson"; done
aura --help
aura examples/hello.aura
```

Also run any focused tests and domain-specific checks relevant to the changed feature. If Blender, a browser, GPU, or other external application is unavailable, say so; do not fabricate a successful integration test.

## Language implementation rules

- Keep the grammar, parser, interpreter, reference, examples, and tests in sync.
- Add regression tests for bugs before or alongside fixes.
- Test both successful behavior and invalid inputs/error cases.
- Preserve source locations in diagnostics and avoid swallowing exceptions.
- Keep runtime limits documented; the current interpreter is not a security sandbox.
- Do not expose arbitrary host capabilities to Aura programs without an explicit design, threat model, permissions, and tests.
- Avoid changing syntax or public APIs silently; document compatibility impact.

## Project legal and security policies

- The repository currently uses the MIT licence in `LICENSE`; do not claim that it eliminates all legal risk.
- Read `docs/legal-and-release-policy.md` before changing licences, adding dependencies/assets, or preparing a release.
- Preserve third-party notices and verify licences for code, datasets, fonts, media, models, and assets.
- Read `SECURITY.md` before handling vulnerability reports. Never put exploit details or secrets in public issues.
- The Aura name has not been trademark-cleared; do not claim exclusive ownership or registration.

## Learning Aura and app directory

- Teach beginners with `docs/learn-aura.md` and the twelve runnable lessons in `examples/academy/`.
- Inspect app and integration status with `python -m aura apps list` and `python -m aura apps show ID`.
- Read `docs/apps-plugins-connectors.md` and `docs/plugin-and-connector-development.md` before designing plugins or connectors.
- Validate metadata with `python -m aura plugin validate FILE` and `python -m aura connector validate FILE`.
- Use the JSON Schemas in `schemas/` when authoring manifests.
- The validator does not execute plugins or contact external services; do not describe it as a plugin runtime.
- Never treat an external application, provider connector, or planned adapter as a working Aura runtime feature.

## AI and editor interoperability

- Prefer standard project conventions: `AGENTS.md`, `.github/copilot-instructions.md`, `CLAUDE.md`, `GEMINI.md`, `.cursor/rules/`, `.aider.conf.yml`, `.roo/rules/`, `.clinerules/`, `.windsurf/rules/`, and `.continue/rules/`, `.agents/skills/`, `.claude/skills/`, and `.github/skills/`.
- Do not assume every AI product automatically reads every instruction file. Tell users how to attach or point their agent at `AGENTS.md`.
- Use the official language reference and examples rather than guessing syntax.
- When a tool cannot run Aura directly, use the Python package/CLI and report the exact limitation.

## Roblox development

- Roblox runtime scripts must use Luau in Roblox Studio; Roblox does not execute Aura programs.
- Read `.agents/skills/aura-roblox/SKILL.md` (or the equivalent provider skill) and `examples/roblox/README.md` before Roblox work.
- Keep server-authoritative state on the server. Validate remote input, rate-limit sensitive actions, and never trust client-provided rewards or permissions.
- The Roblox starter is a Luau sample with static CI checks; it is not a live Studio bridge and is not executed by Aura.

## Specialist skills

First run `python -m aura skill list` (or `aura skill list`) and inspect the closest Aura-native skill with `aura skill show SKILL_ID --json`. The 45 reusable Aura-authored packs live in `aura/skillpacks/` and are documented in `docs/ai-skill-library.md`. Then use the narrowest matching provider skill: `aura-language`, `aura-roblox`, `game-development`, `blender-3d`, `media-production`, `visual-design`, `study-learning`, `software-quality`, `web-app-development`, or `ai-tooling`. Skills are instructions, not installed applications, connectors, permissions, or a security boundary.

## Secret and privacy protection

- Never commit `.env`, API keys, passwords, tokens, cookies, private keys, or personal data.
- Do not paste credentials into prompts, source files, examples, tests, or logs.
- Use environment variables or an approved secret manager; redact sensitive output.
- Do not upload private source, media, school work, or client data to external AI services without permission.
- If a secret is committed, revoke/rotate it; removing the visible line does not remove it from Git history.

## Game, Blender, video, and creative workflows

Aura does not currently ship an engine or creative application. For integrations, first check whether the target app and its SDK are installed. Add an isolated adapter and a smoke test only when a real API exists. Keep project files safe and make edits non-destructive. Never claim Blender, game-engine, video-render, streaming, or GPU tests passed unless those tools actually ran.

## Definition of done

A change is complete only when implementation, tests, documentation, example/fixture, and applicable CI checks agree. State what was not tested.
