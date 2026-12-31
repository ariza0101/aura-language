# Aura engineering principles and quality gates

A dream language needs engineering discipline. This document defines how Aura should grow without becoming a collection of untested promises.

## 1. Design principles

1. Correctness before feature count.
2. Excellent human readability and machine-readable structure.
3. Safe defaults with explicit escape hatches for systems programming.
4. Performance measured rather than advertised.
5. Stable interfaces and carefully managed compatibility.
6. Interoperability with existing ecosystems.
7. Accessibility and portability as core requirements.
8. Small, composable language features.
9. Documentation and examples shipped with implementation.
10. Security and privacy designed from the start.

## 2. Language layers

- **Aura Core:** syntax, semantics, values, modules, errors, and language specification.
- **Aura Runtime:** execution, memory, concurrency, I/O, and platform services.
- **Aura VM:** portable bytecode execution.
- **Aura Native:** native compiler, optimiser, linker integration, and debugging information.
- **Aura Standard Library:** stable cross-platform APIs.
- **Aura SDK:** project tools, templates, tests, and documentation.
- **Aura Agent Interface:** structured project, build, test, debug, and preview tools.
- **Aura Platform Libraries:** web, desktop, mobile, data, networking, and system integrations.
- **Aura Engine:** game and real-time 3D technologies.
- **Aura Studio:** visual editor and development environment.

## 3. Compiler and runtime strategy

- Define language semantics before optimising them.
- Keep interpreter and VM behaviour covered by shared conformance tests.
- Introduce bytecode with versioning and validation.
- Design a native backend only after the core value model and calling conventions are clear.
- Benchmark compiler throughput, startup, throughput, latency, memory, and binary size.
- Evaluate LLVM or other established compiler backends against a custom backend before committing.
- Use sanitizers, fuzzing, and property-based tests.
- Make unsafe code visible and reviewable.
- Avoid hidden allocations and unpredictable pauses in real-time profiles.
- Support debug builds with useful symbols and optimised builds with source mapping.

## 4. Compatibility and ecosystem policy

- Semantic versioning for public APIs and tools.
- Documented language editions or feature versions.
- Dependency lockfiles and reproducible builds.
- Deprecation periods and migration tools.
- Package signatures and provenance.
- Stable plugin interfaces with explicit compatibility ranges.
- Clear support windows for platforms and toolchains.

## 5. Security and privacy

- Threat model compiler, package manager, runtime, editor, cloud services, and agent interfaces separately.
- Treat project files, dependencies, model output, and plugins as untrusted input.
- Apply least-privilege permissions to filesystem, network, process, device, and deployment actions.
- Require confirmation for destructive or externally visible operations.
- Protect secrets from source files, logs, and browser bundles.
- Keep telemetry opt-in and minimise collected data.
- Provide sandboxing only when its isolation properties are actually tested and documented.

## 6. Test strategy

Every component should have relevant tests:
- Unit and property-based tests.
- Parser and compiler conformance tests.
- Fuzz tests for parsers, file formats, and protocol boundaries.
- Integration and end-to-end tests.
- Cross-platform compatibility tests.
- Accessibility and UI automation tests.
- Security tests and dependency audits.
- Performance and memory benchmarks.
- Real-device tests for mobile, embedded, and hardware features.
- Visual and gameplay regression tests for creative tools.

## 7. Release maturity labels

- **Proposal:** idea or design document only.
- **Prototype:** experimental implementation with limited validation.
- **Alpha:** usable by testers, APIs may change.
- **Beta:** feature-complete for a defined scope, broader testing underway.
- **Stable:** documented compatibility policy, tests, security review, and supported release process.

Never label a feature stable merely because a demo works.

## 8. Roadmap execution order

1. Stabilise and test the current interpreter.
2. Formalise the language grammar and semantics.
3. Add collections, modules, diagnostics, formatter, and package foundations.
4. Build conformance tests and the bytecode VM.
5. Design the type system and memory model.
6. Add the agent interface and language server.
7. Build standard library and native compiler foundations.
8. Add desktop and web platform libraries.
9. Add AI framework and integrations.
10. Build game/3D tooling and asset pipelines.
11. Expand to mobile, data, embedded, cloud, and systems targets.
12. Pursue OS and kernel work only after a mature systems subset and toolchain exist.

## 9. Definition of done

A feature is complete only when:
- The code is committed and works.
- Tests pass in supported environments.
- Documentation matches actual behaviour.
- A runnable example demonstrates it.
- Errors and edge cases are handled.
- Security and privacy implications are reviewed.
- Performance claims have reproducible measurements.
- Compatibility and limitations are stated.
