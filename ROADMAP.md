# Aura roadmap

This roadmap describes intended work, not implemented features. A milestone is complete only when code, tests, documentation, sample projects, and relevant benchmarks exist.

## 0.1 foundation — committed, validation in progress

- [x] Lexer, parser, tree-walking interpreter, basic expressions and statements
- [x] Functions, closures, CLI, REPL, starter built-ins
- [x] Initial tests, language reference, architecture notes
- [x] AI-first, web, and game/3D platform specifications
- [ ] Confirm all tests pass in CI and fix any regressions
- [ ] Improve diagnostics with source excerpts, stable codes, and call traces
- [ ] Arrays, maps, iteration, and standard collection APIs
- [ ] Modules, imports, package metadata, and dependency resolution
- [ ] Formatter, linter, debugger hooks, and language-server protocol

## 1. Language and runtime

- [ ] Formal grammar, semantic specification, versioning, and compatibility policy
- [ ] Explicit value model, robust errors, and predictable scope/mutation semantics
- [ ] Bytecode format and virtual machine
- [ ] Optional static type checking, inference, generics, traits, and interfaces
- [ ] Memory-safe runtime design, FFI, and WebAssembly target
- [ ] Async/await, structured concurrency, networking, and I/O libraries
- [ ] Native compiler, optimisation pipeline, profiling, and reproducible benchmarks
- [ ] Cross-compilation and platform packaging

## 2. AI-first language and agent tooling

- [ ] Machine-readable language manifest, grammar, API schemas, and structured diagnostics
- [ ] Official agent benchmark corpus and versioned reference examples
- [ ] Aura Agent Interface (AAI) for project inspection, symbol search, build, test, run, debug, and preview
- [ ] LSP server, editor integrations, autocomplete, refactoring, and code navigation
- [ ] JSON-RPC tool interface and optional MCP adapters
- [ ] Agent-readable scene, asset, animation, route, test, and profiler inspection
- [ ] Automated agent evaluation for correctness, security, accessibility, visual quality, and performance
- [ ] Explicit permissions, audit logs, sandboxing, and approval gates for external side effects

## 3. Aura AI framework

- [ ] Provider-neutral hosted and local model adapters
- [ ] Streaming text and multimodal interfaces where supported
- [ ] Typed tool calling, agent orchestration, cancellation, and budgets
- [ ] Embeddings, retrieval, vector stores, reranking, and citations
- [ ] Prompt/version management, evaluation datasets, and regression tests
- [ ] Secure secrets, observability, privacy controls, and policy enforcement

## 4. Web platform

- [ ] Reactive UI and component model
- [ ] Responsive, accessible frontend framework and design system
- [ ] Routing, forms, state management, SSR, static generation, and hydration
- [ ] Backend HTTP framework, APIs, WebSockets, authentication, and authorisation
- [ ] Database, caching, queues, file storage, and background jobs
- [ ] Browser testing, visual regression, accessibility, and performance tooling
- [ ] 3D web APIs through WebGL/WebGPU adapters
- [ ] Deployment adapters, CI/CD, observability, and secure production defaults

## 5. Games, 3D, animation, and modding

- [ ] Game loop, ECS/scene graph, input, UI, and gameplay APIs
- [ ] 2D renderer and asset pipeline
- [ ] 3D renderer, materials, lighting, shaders, cameras, and GPU profiling
- [ ] Physics, collision, navigation, and simulation integrations
- [ ] Skeletal animation, IK, retargeting, blend trees, facial animation, and cinematics
- [ ] 3D asset import/export, procedural tools, materials, rigging, and validation
- [ ] Visual scene editor, object explorer, inspector, asset browser, and debugger
- [ ] Multiplayer client/server, replication, matchmaking, and dedicated server tooling
- [ ] ModKit with versioned APIs, permissions, sandboxing, packaging, and compatibility checks
- [ ] Roblox-style creator workflow for user-generated games, avatars, worlds, and experiences
- [ ] Desktop, web, and mobile targets; console targets only through approved SDK programmes

## 6. Aura ecosystem

- **Aura Native:** compiled applications and systems programming.
- **Aura Script:** embeddable scripting for larger applications and engines.
- **Aura Build:** reproducible builds, dependency management, and asset cooking.
- **Aura Hub:** packages, plugins, templates, and approved community assets.
- **Aura Studio:** visual development environment and editor suite.
- **Aura Engine:** game and real-time 3D runtime and tools.
- **Aura Creator:** beginner-friendly game and app creation workflows.
- **Aura ModKit:** modding APIs, validation, packaging, and compatibility.
- **Aura AI:** model integration, tool calling, retrieval, and AI application framework.
- **Aura Cloud:** optional cloud builds, collaboration, and deployment integrations.

## Engineering gates

- Never mark a feature complete because a document describes it.
- Require automated tests, docs, examples, and compatibility notes.
- Security-sensitive features require threat modelling and permission boundaries.
- Performance claims require reproducible benchmarks on named hardware and workloads.
- Integrate proven engines, renderers, physics, and content tools where that is more reliable than reinventing them.
- Do not claim Aura beats C++, replaces established engines, or is AAA-ready without independent evidence.
