---
name: game-development
description: Plan, implement, test, profile, and ship games across Roblox, Godot, Unity, Unreal, Bevy, web, and custom engines. Use for gameplay systems, architecture, tools, assets, builds, and multiplayer.
---

# Game development workflow

## Choose the real target
- Roblox: Luau + Roblox Studio.
- Godot: GDScript or C# according to the project.
- Unity: C# and Unity packages.
- Unreal: C++ and Blueprints.
- Bevy: Rust.
- Web games: TypeScript/JavaScript and the selected framework.
- Aura: use only for standalone logic and tooling supported by the current interpreter. It is not a game engine.

Read the engine's project files and official versioned docs before writing code. Never translate a script into Aura just because this repository is named Aura.

## Build in vertical slices
1. Confirm target engine/version, platforms, input, camera, save model, multiplayer model, and performance budget.
2. Implement one playable loop before building broad systems.
3. Keep gameplay state, presentation, input, persistence, and networking separate.
4. Add deterministic tests for pure logic; add engine integration tests for scene/physics/network behaviour.
5. Build an asset pipeline with source files, import settings, naming, versioning, and reproducible exports.
6. Profile representative scenes on target hardware. Measure frame time, memory, draw calls, loading, and network use.
7. Automate builds and smoke tests; retain logs and build artefacts.
8. Document controls, configuration, dependencies, and how to reproduce the build.

## Production systems
Consider input remapping, accessibility, save migrations, localisation, audio mixing, settings, telemetry privacy, crash reporting, anti-cheat boundaries, matchmaking, patching, and platform certification where relevant.

## Security
Treat clients as untrusted in multiplayer. Validate all authoritative actions on servers. Do not store secrets in source or commit private assets. Ask before publishing, deleting, spending money, or modifying live services.

## Honesty
A catalogue listing does not mean Aura controls an engine. Only claim a build, scene, export, or runtime test when that tool actually ran. Distinguish prototype, vertical slice, beta, and release.
