# Aura master roadmap

This roadmap is a long-term vision, not a list of implemented features. Every capability is marked complete only after working code, tests, documentation, examples, and relevant validation exist.

## 0.1 interpreter foundation

- [x] Initial lexer, parser, tree-walking interpreter, functions, closures, CLI, and REPL
- [x] Initial language reference, tests, and example program
- [x] AI-first, web, game/3D, desktop/OS, and expanded computing specifications
- [x] Confirm CI passes on the latest main commit and resolve all regressions
- [x] Structured diagnostics with stable codes/phases and lexical/parser line-column locations
- [ ] End-to-end source spans and runtime function call traces
- [x] Array and map literals, indexed reads and writes, and collection built-ins
- [x] Indexed assignment and array/string slicing with optional bounds and steps
- [x] Deterministic `for-in` iteration over a start-of-loop snapshot
- [ ] Fully specified cross-backend value semantics and equality rules
- [x] File-based modules and imports with namespaces, caching, and cycle detection
- [x] Parse-only syntax checker (`aura check`); does not execute source
- [x] Syntax-validating, indentation-only formatter and configurable source linter
- [x] Local-first package manager with source-tree lock hashes and safe local installation
- [x] Parse-only syntax checking and expanded string standard library
- [x] Runtime assertion built-in for executable checks
- [x] Basic try/catch, finally, and explicit throw semantics
- [x] Multi-branch if/elif/else conditionals
- [x] Match/case expression matching with a final wildcard case
- [x] Aura-native test runner with isolated test files and CI smoke coverage
- [x] Aura-only plugin source format, scaffolding, validation, and trusted interpreter execution
- [ ] Permission broker, plugin isolation, package signing, and connector runtime
- [x] Aura-native skill packs and machine-readable skill CLI

## 1. Language and compiler

- [x] Versioned 0.1 grammar and implemented-semantics specification
- [x] Conservative, opt-in static type inference for provable local contradictions
- [ ] Stable language-wide type/value model and sound gradual typing
- [ ] Generics, traits, interfaces, and algebraic data types
- [x] Initial bytecode instruction set and verified stack VM for its explicitly supported syntax subset
- [ ] Full interpreter/VM feature parity, portable bytecode format, and compatibility guarantees
- [ ] Memory-safe runtime and explicit unsafe systems subset
- [ ] Native compiler and optimising backend
- [ ] Debug information, profiler, sanitizers, and fuzzing
- [ ] SIMD, concurrency, async/await, and GPU compute integrations
- [ ] FFI, WebAssembly, and cross-compilation

## 2. AI-first development

- [x] Machine-readable `aura.json` manifest, documented grammar, and JSON syntax/type diagnostics
- [ ] Complete machine-readable API and diagnostic schema with source spans
- [ ] Aura Agent Interface for inspect, search, build, test, run, debug, and preview
- [ ] Language server, editor intelligence, refactoring, and code navigation
- [x] Versioned agent task corpus and CI-executed evaluation benchmark
- [ ] Broader multi-model, multi-run evaluation with published baselines
- [ ] Scene, asset, animation, UI, and profiler inspection APIs
- [ ] Permissioned tool access, audit logs, and approval gates

## 3. Aura AI

- [ ] Hosted and local model provider adapters
- [ ] Text and multimodal model APIs where supported
- [ ] Streaming, structured output, and typed tool calling
- [ ] Agent orchestration, budgets, cancellation, and state management
- [ ] Embeddings, retrieval, vector stores, reranking, and citations
- [ ] Evaluation, observability, privacy, and secure secrets

## 4. Web and cloud

- [ ] Reactive UI and component framework
- [ ] Responsive, accessible design system and routing
- [ ] SSR, static generation, hydration, and browser rendering
- [ ] Backend HTTP, APIs, WebSockets, authentication, and authorisation
- [ ] Databases, caching, queues, storage, and background jobs
- [ ] Browser automation, visual regression, accessibility, and performance tests
- [ ] WebGL/WebGPU 3D web integrations
- [ ] Cloud, edge, container, CI/CD, and deployment adapters

## 5. Desktop applications and professional software

- [ ] Cross-platform desktop UI framework
- [ ] Native windows, menus, dialogs, notifications, and accessibility
- [ ] Multi-window, docking, document, and plugin frameworks
- [ ] Native APIs and platform interoperability
- [ ] Installers, signing, update, rollback, and distribution tooling
- [ ] Examples: editors, office tools, creative software, IDEs, media tools, business apps

## 6. Operating systems and systems software

- [ ] Low-level systems subset and predictable runtime profile
- [ ] Kernel, boot, memory, process, and device-driver experiments
- [ ] Filesystem, networking, and system service integrations
- [ ] User-space services, shell, utilities, and desktop environment exploration
- [ ] Hardware test strategy, ABI, security boundaries, and recovery tooling

## 7. Games, 3D, animation, and modding

- [ ] Game loop, ECS/scene graph, input, UI, and gameplay APIs
- [ ] 2D and 3D renderers, materials, lighting, shaders, and GPU profiling
- [ ] Physics, collision, navigation, and simulation integrations
- [ ] Skeletal animation, IK, rigging, retargeting, facial animation, and cinematics
- [ ] Asset import/export, procedural tools, materials, and validation
- [ ] Scene editor, object explorer, inspector, asset browser, debugger, and profiler
- [ ] Multiplayer, replication, dedicated servers, and matchmaking
- [ ] Secure ModKit and Roblox-style creator workflows
- [ ] Desktop, web, and mobile game targets

## 8. Mobile and multi-device

- [ ] iOS and Android integrations
- [ ] Cross-platform mobile UI, navigation, and lifecycle
- [ ] Touch, sensors, camera, audio, and platform permissions
- [ ] Offline-first storage, sync, and notifications
- [ ] Battery-aware performance, accessibility, and release packaging

## 9. Data, science, and automation

- [ ] Numerical computing, statistics, linear algebra, and data frames
- [ ] Data pipelines, analytics, visualisation, and notebooks
- [ ] Machine learning and accelerator integrations
- [ ] Scientific simulation and reproducible computing
- [ ] Shell, task, browser, and workflow automation with permission controls

## 10. Robotics and embedded systems

- [ ] Embedded runtime profiles and cross-compilation
- [ ] Hardware abstraction and device integrations
- [ ] Sensor, actuator, and communication interfaces
- [ ] Real-time scheduling and deadline monitoring
- [ ] Robotics simulation, kinematics, planning, and sensor fusion
- [ ] Hardware-in-the-loop validation and fail-safe design

## 11. Security, accessibility, and enterprise

- [ ] Secure-by-default APIs, capability permissions, and sandboxing
- [ ] Dependency signing, provenance, SBOM, scanning, and reproducible builds
- [ ] Fuzzing, static analysis, sanitizers, and security tests
- [ ] Screen readers, keyboard access, localisation, RTL, and reduced motion
- [ ] Enterprise identity, SSO, audit, multi-tenancy, and managed deployment

## 12. Aura ecosystem

- **Aura Core:** language syntax and semantics.
- **Aura Runtime:** execution, memory, concurrency, and I/O.
- **Aura VM:** portable bytecode execution.
- **Aura Native:** native compiler and high-performance applications.
- **Aura Script:** embeddable scripting.
- **Aura Build:** builds, packages, dependencies, and asset cooking.
- **Aura Hub:** packages, plugins, templates, and assets.
- **Aura Studio:** visual development environment.
- **Aura Engine:** games and real-time 3D.
- **Aura Creator:** approachable app and game creation.
- **Aura ModKit:** safe modding and extension tooling.
- **Aura AI:** AI application and agent framework.
- **Aura Cloud:** optional cloud build and deployment integrations.

## Execution rules

- Stabilise the language and runtime before trying to ship every platform.
- Prefer proven libraries and standards over unnecessary reinvention.
- Keep planned, prototype, beta, and stable capabilities clearly distinguished.
- Every feature needs tests, docs, examples, and compatibility notes.
- Security-sensitive work needs threat modelling and permission boundaries.
- Performance claims require reproducible benchmarks on named hardware and workloads.
- Do not claim Aura replaces Windows, C++, established game engines, or professional creative tools until real capabilities are implemented and independently validated.


## 13. Creative editing and production suite

- [ ] Shared creative UI foundation: docks, timelines, node graphs, layers, history, autosave, and plugin APIs
- [ ] Aura Edit: multitrack video, multicam, proxies, colour grading, titles, compositing, and export queues
- [ ] Aura Image: layers, masks, RAW workflows, retouching, vector tools, typography, and batch processing
- [ ] Aura Audio: recording, multitrack editing, MIDI, mixing, effects, mastering, and spatial audio
- [ ] Aura Motion: node compositing, motion graphics, tracking, keyframes, and render queues
- [ ] Aura 3D: modelling, sculpting integrations, UVs, materials, rigging, animation, and rendering
- [ ] Aura CAD: parametric design, assemblies, constraints, and technical drawing
- [ ] AI-assisted editing with human review, non-destructive operations, provenance, and licensing safeguards
- [ ] Hardware-accelerated media pipelines, colour management, codec validation, and real-media test corpus
- [ ] Collaborative review, versioning, media relinking, cloud rendering, and production delivery workflows


## 14. Film, television, and cinematic production

- [ ] Aura Story: screenplay editor, story development, script versions, and production bibles
- [ ] Aura Board: storyboards, shot lists, previs, and animatics
- [ ] Aura Production: script breakdowns, budgets, schedules, call sheets, locations, and crew workflows
- [ ] Aura Dailies: on-set media ingest, checksum verification, proxies, camera reports, and review
- [ ] Aura Stage: virtual production, real-time environments, camera tracking, and LED-stage integrations
- [ ] Aura Edit: professional editorial, multicam, conform, turnovers, and timeline interchange
- [ ] Aura VFX: compositing, tracking, rotoscoping integrations, paint, simulations, and shot management
- [ ] Aura Animate: character, creature, motion-capture, and cinematic animation workflows
- [ ] Aura Sound: production sound, ADR, Foley, dialogue, music, mixing, and stems
- [ ] Aura Colour: managed colour workflows, grading, HDR/SDR, scopes, and finishing
- [ ] Aura Deliver: QC, cinema/broadcast/streaming packages, captions, masters, and archive
- [ ] Secure collaboration, rights/consent tracking, AI provenance, and production approvals
- [ ] Validate interoperability, timecode, sync, colour, audio, deliverables, and real-world production workflows


## 15. Advanced effects, sound design, and 3D creation

- [ ] Large editable video-effects library: colour, blur, glow, lens, distortion, keying, tracking, repair, stylisation, and time effects
- [ ] Node-based effect authoring, reusable groups, presets, keyframes, expressions, and GPU shader integration
- [ ] Transition, title, typography, motion-graphics, and template creation systems
- [ ] Audio synthesis: subtractive, additive, wavetable, FM, granular, physical modelling, and sample instruments
- [ ] Sound-design and Foley workflows, procedural ambience, impacts, textures, and sound libraries
- [ ] Professional mixing/mastering, plugin interoperability, spatial audio, metering, and stems
- [ ] Full 3D modelling, sculpting, retopology, UV, texture painting, PBR materials, and node shaders
- [ ] Lighting, camera, rendering, AOVs, compositing handoff, render queues, and render-farm integrations
- [ ] Rigging, facial animation, motion capture, retargeting, and simulation integrations
- [ ] Procedural geometry, environments, reusable node systems, and asset pipelines
- [ ] Regression tests for image, audio, geometry, animation, rendering, performance, and compatibility


## 16. Live production, photography, simulation, XR, and publishing

- [ ] Aura Live: multicamera switching, streaming, replay, live graphics, captions, and recording safeguards
- [ ] Aura Capture and Aura Photo: RAW workflows, tethered capture integrations, cataloguing, batch processing, and print proofing
- [ ] Aura Sim: advanced physics, fluids, smoke, fire, destruction, crowds, terrain, and procedural environments
- [ ] Aura Mocap: motion/performance capture ingest, retargeting, cleanup, facial capture, and take libraries
- [ ] Aura XR: VR/AR authoring, 360 media, spatial audio, device integrations, and performance validation
- [ ] Aura Publish: page layout, vector design, typography, long documents, preflight, and print-ready output
- [ ] Aura Product: product visualisation, configurable variants, turntables, and digital-twin workflows
- [ ] Aura Review: secure browser-based review, frame-accurate notes, version comparison, and approvals
- [ ] Aura Hub: permissioned plugin ecosystem, asset/preset libraries, signing, compatibility, and rollback
- [ ] Validate capture, streaming, simulation, colour, print, XR, accessibility, security, and recovery workflows


## 17. Engineering, manufacturing, music, animation, and learning

- [ ] Aura Architect: parametric architecture, BIM, building documentation, coordination, and schedules
- [ ] Aura Engineer: mechanical, electrical, product design, assemblies, schematics, and engineering drawings
- [ ] Aura SimLab: FEA/CFD integrations, mechanism analysis, optimisation, and validated result visualisation
- [ ] Aura Fabricate: 3D printing, mesh repair, slicing integrations, CNC, laser cutting, and nesting
- [ ] Aura Music: DAW, MIDI, instruments, notation, recording, mixing, and mastering
- [ ] Aura Podcast: multitrack voice, transcript-linked editing, cleanup, captions, and publishing workflows
- [ ] Aura Animate 2D: illustration, frame animation, character rigs, lip sync, and stop motion
- [ ] Aura Storyworld: branching narratives, interactive cinematics, and real-time experiences
- [ ] Aura Geo: GIS, maps, terrain, point clouds, and coordinate-aware 3D worlds
- [ ] Aura Learn: accessible interactive lessons, training simulations, and educational media
- [ ] Aura Brand: design systems, packaging, brand assets, and campaign production
- [ ] Aura Flow: cross-application workflow automation, project graphs, and auditable job orchestration
- [ ] Validate formats, geometry, engineering reference cases, audio, animation, GIS, accessibility, and recovery


## 18. Games, video editing, clipping, and streaming

- [ ] Aura Engine: integrated 2D/3D editor, rendering, physics, world building, gameplay, animation, audio, and profiling
- [ ] Multiplayer foundations: replication, matchmaking, dedicated servers, reconnect, moderation, and anti-cheat integration points
- [ ] Game creation products: RPG, racing, sports, simulation, sandbox, creator, modding, and replay workflows
- [ ] Game asset pipeline: import, optimisation, validation, licensing, package versions, and reproducible builds
- [ ] Aura Edit: professional multitrack timeline, multicam, proxies, audio, effects, colour, and delivery
- [ ] Aura Clips: transcript-assisted highlights, gameplay clips, short-form reframing, captions, batch editing, and exports
- [ ] Aura Stream: scenes, capture sources, audio mixing, recording, stream health, captions, and secure destination profiles
- [ ] Aura Broadcast: multicamera live production, graphics, replay, remote guests, rundown, and redundancy
- [ ] Aura Replay: gameplay capture, event markers, facecam/audio sync, replay browser, and clip handoff
- [ ] Aura Thumbnail and Creator Hub: channel graphics, media library, rights metadata, review, and project organisation
- [ ] Aura AI production assistant: reversible edit plans, project-aware agents, test tools, and human approvals
- [ ] Cross-product handoff between games, replays, clips, video, audio, graphics, and publishing
- [ ] Validate real media, frame accuracy, exports, stream stability, game performance, privacy, and accessibility


## 19. Creator studio and media operations

- [ ] Aura Capture: multi-source screen/game/camera/audio capture, markers, health diagnostics, and recovery
- [ ] Aura Clips: transcript-assisted highlights, reframing, captions, batch variants, and source-linked edits
- [ ] Aura Stream: scenes, source management, audio routing, stream health, local recording, and secure destinations
- [ ] Aura Broadcast: multicamera production, rundown, remote guests, replay, operator roles, and redundancy
- [ ] Aura Replay: gameplay/event markers, synchronized sources, review, and clip handoff
- [ ] Creator workspace: shared media graph, metadata, asset identity, templates, archives, and cross-product handoff
- [ ] Publishing operations: calendars, platform validation, rights tracking, analytics imports, and archive packages
- [ ] Permission-scoped production agents with reversible plans, audit logs, and approval gates
- [ ] Validate long-duration capture, stream stability, sync, exports, privacy, accessibility, recovery, and interoperability


## 20. Media Foundry, Game Studio, Film Studio, AI training, and QA

- [ ] Aura Game Studio genre templates: platformers, RPGs, strategy, simulation, racing, sports, puzzle, rhythm, horror, survival, sandbox, educational, and multiplayer games
- [ ] Complete game creation workflow: editor, visual scripting, 2D/3D tools, animation, physics, audio, UI, assets, profiling, packaging, and release
- [ ] Aura Film Studio: screenwriting, storyboards, previs, budgets, schedules, production reports, dailies, editorial, VFX, sound, colour, finishing, and delivery
- [ ] Aura Animation Studio: 2D, 3D, stop-motion, rigging, character/creature animation, motion capture, and cinematic workflows
- [ ] Media Foundry: video, image, audio, motion graphics, 3D, podcasts, capture, live streaming, clips, and creator publishing
- [ ] Aura AI Lab: governed datasets, model evaluation, fine-tuning adapters, training orchestration, experiment tracking, model registry, and deployment
- [ ] Specialist AI assistants for coding, game QA, film continuity, editing, captions, audio diagnostics, asset management, and release engineering
- [ ] Aura QA: unit, property, fuzz, integration, end-to-end, visual/audio/media golden tests, compatibility, performance, accessibility, security, and recovery
- [ ] Continuous integration with pull-request gates, nightly matrices, regression tracking, signed evidence bundles, and rollback tests
- [ ] Validate complete user journeys and real exported artifacts before marking any product capability complete
