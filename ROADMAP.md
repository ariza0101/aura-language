# Aura roadmap

This roadmap describes intended work, not implemented features. A milestone is complete only when its implementation, tests, documentation, and relevant benchmarks are present.

## Foundation — in progress

- [x] Lexer, parser, interpreter, basic expressions and statements
- [x] Functions, closures, CLI, REPL, starter built-ins
- [x] Initial tests and language reference
- [ ] Better diagnostics with source excerpts and call traces
- [ ] Arrays, maps, iteration, and standard collection APIs
- [ ] Modules, imports, package metadata, and dependency resolution
- [ ] Formatter, linter, debugger hooks, and language-server protocol

## Runtime and compiler

- [ ] Stable bytecode format and virtual machine
- [ ] Static type checking as an optional mode; generics and traits
- [ ] Native compiler and optimisation pipeline
- [ ] Profiling, benchmarks, reproducible builds, and cross-compilation
- [ ] Memory-safe runtime design, FFI, and WebAssembly target
- [ ] Async/await, structured concurrency, and networking libraries

## Aura ecosystem

- **Aura Native:** compiled applications and systems programming
- **Aura Script:** embeddable scripting for larger applications
- **Aura Build:** reproducible build and package tooling
- **Aura Hub:** package and plugin ecosystem
- **Aura Studio:** visual development environment
- **Aura Engine:** game and real-time 3D development tools
- **Aura AI:** model integration, tool calling, retrieval, and AI application framework
- **Aura Cloud:** cloud build and deployment integrations

## Game and 3D direction

Explore 2D/3D rendering, graphics API backends, shaders, materials, lighting, animation, physics, audio, asset pipelines, world streaming, multiplayer, editor tooling, and profiling. Integrate with proven native engines where that is more practical than building every subsystem from scratch.

## Engineering gates

Every major feature needs automated tests, clear documentation, compatibility notes, security review where relevant, and benchmarks for performance claims. Aura will not claim to outperform C++ or be production-ready for AAA games without independent, reproducible evidence.
