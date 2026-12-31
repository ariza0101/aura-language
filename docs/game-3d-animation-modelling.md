# Aura games, 3D, animation, and modding platform

## Goal

Aura should become a productive language for making games and interactive 3D experiences, including Roblox-style user-generated games, standalone games, animation systems, character tools, level editors, and modding pipelines. The goal includes both approachable scripting and high-performance native systems. This is a roadmap specification, not a claim that Aura 0.1 can currently build or run games.

## 1. Game programming

- Game loop, fixed and variable timestep, frame pacing, pause/resume, and time scaling.
- Entity-component-system architecture and scene graph options.
- Input mapping for keyboard, mouse, controller, touch, accessibility devices, and rebinding.
- Character controllers, cameras, collision, triggers, raycasts, and navigation.
- Gameplay state machines, quests, dialogue, inventory, crafting, abilities, combat, and progression systems.
- Event buses, signals, messaging, and deterministic simulation options.
- Save/load, checkpoints, settings, localisation, and user profiles.
- UI toolkit for HUDs, menus, inventories, maps, dialogue, and in-game editors.
- Hot reload and rapid play-test workflows.

## 2. 2D and 3D rendering

- 2D sprites, atlases, tilemaps, parallax, particles, skeletal 2D animation, and UI.
- 3D meshes, transforms, cameras, materials, physically based rendering, and lighting.
- Shadows, reflections, global illumination options, volumetrics, decals, and post-processing.
- Forward, deferred, and mobile-friendly rendering paths.
- Vulkan, DirectX, Metal, and WebGPU backend exploration through an abstraction layer.
- Shader language, shader graph, compute shaders, and GPU profiling.
- Terrain, foliage, water, sky, weather, and procedural environment tools.
- Level of detail, occlusion culling, instancing, streaming, batching, and memory budgets.
- Frame capture, GPU timings, render statistics, and visual debugging.

## 3. Physics and simulation

- Rigid bodies, collision shapes, joints, constraints, and character physics.
- Broadphase/narrowphase collision, raycasts, sweeps, and overlap queries.
- Vehicles, cloth, soft bodies, ragdolls, ropes, and destruction as optional modules.
- Navigation meshes, pathfinding, steering, and crowd movement.
- Deterministic physics options for replay and network synchronisation.
- Profiling and debug visualisation.
- Integrate proven physics libraries when safer and more reliable than writing a new solver.

## 4. Animation and cinematic tools

- Skeletal rigs, bones, skinning, inverse kinematics, and retargeting.
- Animation clips, timelines, tracks, keyframes, curves, and interpolation.
- Blend trees, state machines, layered animation, masks, and additive animation.
- Root motion, motion warping, procedural animation, and constraints.
- Facial animation, blend shapes, visemes, and lip-sync pipelines.
- Camera rigs, cinematic sequences, cutscenes, timelines, and event tracks.
- Animation compression, LOD, streaming, and runtime performance tools.
- Import/export pipelines for common interchange formats where licensing permits.
- Visual animation editor with preview, scrubbing, keyframe editing, and graph inspection.

## 5. 3D modelling and asset creation

Aura should integrate with professional content tools rather than attempt to replace every modelling application.

- Import/export of common mesh, scene, material, texture, and animation formats.
- Meshes, topology, UVs, normals, tangents, skeletons, and blend shapes.
- Material authoring, node graphs, texture sets, and shader previews.
- Procedural geometry, modifiers, parametric modelling, and geometry nodes.
- Sculpting and retopology integration through external DCC tools.
- Texture painting and baking workflows through integrations.
- Rigging, skinning, weight painting, and retargeting workflows.
- Asset validation, naming rules, scale conventions, pivots, collision meshes, and metadata.
- Batch conversion, compression, mipmaps, texture atlases, and platform-specific import settings.
- Versioned assets, source-control-friendly formats, and deterministic import builds.

## 6. Modding and user-generated content

- Documented mod API with stable versioning and compatibility checks.
- Plugin discovery, enable/disable, dependency resolution, and load ordering.
- Script mods with capability permissions and resource limits.
- Data-driven configuration, item definitions, maps, quests, dialogue, UI themes, and gameplay extensions.
- Asset replacement and override layers with conflict reporting.
- Editor support for custom tools and importers.
- Mod packaging, manifests, signing, integrity checks, and safe distribution.
- Multiplayer server policy for approved mods and version compatibility.
- Sandbox untrusted mods; never treat the current interpreter as a safe mod sandbox.
- Creator-friendly templates, documentation, sample mods, and validation tools.

## 7. Roblox-style creation platform

Aim for a creator workflow with:
- A visual editor for scenes, objects, terrain, UI, and lighting.
- Hierarchical object explorer and property inspector.
- Drag-and-drop asset placement and prefab/template system.
- Script editor with autocomplete, diagnostics, debugging, and hot reload.
- Character rigs, avatars, animation editor, and asset preview.
- Multiplayer play-testing, server/client simulation, replication inspection, and latency simulation.
- Physics constraints, interaction prompts, tools, vehicles, and NPC behaviours.
- Terrain and world-building tools.
- UI editor for responsive in-game interfaces.
- Asset browser, package manager, reusable creator libraries, and project templates.
- Publish pipeline, version history, staged rollout, moderation hooks, reporting, and parental/safety controls for any public user-generated platform.
- Permission model, anti-cheat strategy, server authority, rate limits, and abuse-resistant networking.

## 8. Multiplayer and online services

- Client/server architecture and authoritative server patterns.
- Replication, prediction, interpolation, rollback options, and lag compensation.
- Matchmaking, lobbies, parties, chat, presence, and session management.
- Dedicated server builds, hosting adapters, autoscaling, and telemetry.
- Secure identity, permissions, moderation, reporting, and privacy controls.
- Transport abstraction, encryption, rate limits, and DDoS-aware deployment design.
- Deterministic replay, server logs, and network profiling.

## 9. Audio

- 2D/3D spatial audio, mixers, buses, effects, and snapshots.
- Music and ambience systems, adaptive audio, and event-driven playback.
- Voice chat integrations with privacy and moderation controls.
- Audio import, streaming, compression, and profiling.
- Timeline synchronisation for cinematics and animation.

## 10. AI-assisted game creation

AI agents should be able to:
- Generate a project from a clear game brief and explain the architecture.
- Create and refactor gameplay scripts and data-driven systems.
- Inspect scene hierarchies, assets, animation graphs, and input mappings.
- Build levels from approved assets and constraints.
- Create test scenes and reproducible gameplay tests.
- Run a game, inspect logs, capture screenshots, and review frame output.
- Detect missing assets, broken references, invalid rigs, and shader errors.
- Generate animation state machines and propose retargeting workflows.
- Profile CPU, GPU, memory, draw calls, and network traffic.
- Fix bugs and rerun tests without silently changing unrelated content.
- Create mod templates and validate mod compatibility.
- Produce a change report with files touched, tests run, and known limitations.

AI-generated assets and code must have provenance, licensing checks, human review where needed, and safety controls for public user-generated content.

## 11. Targets and integrations

- Desktop Windows, Linux, and macOS.
- Web builds using WebAssembly/WebGPU where supported.
- Mobile platforms through appropriate native backends.
- Console support only through approved platform programmes and SDK access.
- Interoperate with established engines and DCC tools through documented APIs and import/export pipelines.
- Support scripting inside existing game engines when integration is more practical than replacing the engine.

## 12. Performance and production quality

- Native compilation, multithreading, SIMD, and GPU compute where justified.
- Asset streaming, memory budgets, frame-time budgets, and scalable quality settings.
- Crash reporting, telemetry opt-in, deterministic build metadata, and symbol files.
- Automated unit, integration, gameplay, rendering, networking, and performance tests.
- Profilers and debuggers designed for both humans and agents.
- Benchmarks on representative hardware; no unsupported claim of AAA readiness or superiority over established engines.

## 13. Aura game ecosystem products

- **Aura Engine:** runtime, renderer, physics, animation, audio, networking, and game APIs.
- **Aura Studio:** scene editor, asset browser, script editor, animation editor, profiler, and debugger.
- **Aura Creator:** beginner-friendly project templates and visual creation workflows.
- **Aura ModKit:** mod APIs, packaging, validation, and compatibility tooling.
- **Aura Hub:** packages, plugins, templates, assets, and approved community extensions.
- **Aura Build:** deterministic project builds, asset cooking, platform packaging, and CI integration.

## Completion rule

Every capability remains planned until a working implementation, tests, documentation, sample project, and platform-specific validation exist. Prefer mature third-party libraries and open standards when they improve reliability and reduce unnecessary reinvention.
