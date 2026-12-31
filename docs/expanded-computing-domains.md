# Aura expanded computing domains

This specification expands Aura beyond the initial language, AI, web, and game goals. Every section is a long-term direction until supported by working code, tests, documentation, and validated examples.

## 1. Mobile and multi-device applications

- Native iOS and Android application integrations.
- Cross-platform mobile UI and navigation.
- Touch, gesture, keyboard, pen, camera, microphone, location, and sensor APIs with permissions.
- Offline-first storage and synchronisation.
- Push notification integrations.
- Background tasks within platform limits.
- Secure credential and key storage.
- Deep links, share sheets, widgets, and platform extensions.
- Responsive tablet and foldable layouts.
- Mobile profiling, accessibility, and battery-aware performance.
- Desktop, web, and mobile shared business logic.

## 2. Cloud, distributed systems, and backend infrastructure

- HTTP services, RPC, WebSockets, streaming, and event-driven systems.
- Service discovery, configuration, secrets, and identity integrations.
- Database clients, connection pools, transactions, migrations, and caching.
- Message queues, event streams, schedulers, and background workers.
- Object storage, content delivery, and media pipelines.
- Containers, orchestration, serverless, and edge deployment adapters.
- Observability: logs, metrics, traces, profiles, and health checks.
- Resilience patterns: retries, timeouts, circuit breakers, idempotency, and graceful shutdown.
- Distributed coordination and consistency primitives where appropriate.
- Infrastructure-as-code and deployment automation integrations.
- Multi-region and disaster-recovery patterns.
- Cost and capacity profiling.

## 3. Data, analytics, and scientific computing

- Data structures, numerical computing, statistics, and linear algebra.
- Tables, data frames, columnar formats, and streaming data.
- SQL integrations, query planning, and data warehouse clients.
- Data cleaning, transformation, validation, and pipelines.
- Visualisation, dashboards, and interactive notebooks.
- Machine learning libraries and tensor operations.
- CPU vectorisation, GPU compute, and accelerator adapters.
- Image, audio, geospatial, and time-series processing.
- Scientific simulation and reproducibility tooling.
- Distributed data processing and batch workflows.
- Benchmarking and numerical correctness tests.

## 4. Cybersecurity and secure software engineering

- Memory-safe defaults and explicit unsafe boundaries.
- Capability-based access control and least privilege.
- Cryptographic APIs built on reviewed libraries.
- Secure networking and certificate validation.
- Authentication, authorisation, session management, and secure token handling.
- Secret storage and redaction.
- Dependency lockfiles, provenance, signature verification, and vulnerability scanning.
- Static analysis, taint analysis, fuzzing, sanitizers, and property-based testing.
- Secure update and rollback systems.
- Sandboxed plugin and extension runtimes.
- Audit logging and policy enforcement.
- Threat modelling templates and secure coding guidance.

Aura security tooling is for building and defending software. It should not provide unsafe defaults or turn ordinary applications into stealthy or harmful tools.

## 5. Robotics, embedded systems, and physical computing

- Embedded targets and predictable runtime profiles.
- Microcontroller and single-board computer integrations.
- Hardware abstraction layers and peripheral drivers.
- Serial, I2C, SPI, CAN, USB, and Bluetooth integrations where supported.
- GPIO, timers, sensors, actuators, and motor-control interfaces.
- Real-time scheduling profiles and deadline monitoring.
- Robotics kinematics, motion planning, localisation, and sensor fusion.
- Simulation-first testing and hardware-in-the-loop validation.
- Telemetry, diagnostics, safe shutdown, and fail-safe states.
- Cross-compilation, firmware packaging, and device updates.
- Explicit safety boundaries for physical actuation.

## 6. Browser, networking, and communication software

- Browser embedding and web rendering integrations.
- Networking primitives, DNS, TLS, HTTP, QUIC, and sockets through reviewed libraries.
- Email, calendar, messaging, and collaboration integrations.
- File transfer and synchronisation.
- Proxy and network diagnostics tools.
- Protocol parsers and schema-driven clients.
- Real-time collaboration and presence.
- Privacy-conscious local-first applications.

## 7. Automation and developer productivity

- Shell scripting and task automation.
- File processing and batch workflows.
- Scheduled jobs and event triggers.
- Build, test, release, and deployment pipelines.
- Browser and desktop automation through explicit permissions.
- Reusable command-line tools.
- Structured configuration and environment management.
- Workflow graphs and visual automation.
- Logs, retries, checkpoints, and resumable tasks.

## 8. Interoperability and language integration

- C ABI and FFI.
- C++ interoperability strategy.
- Python embedding and extension interfaces.
- JavaScript/TypeScript and WebAssembly interoperability.
- JVM and .NET integration exploration.
- Native library bindings and generated wrappers.
- Stable data interchange through JSON, CBOR, Protocol Buffers, and other documented formats.
- Language server and debugger protocol support.
- C-compatible headers and generated API bindings where appropriate.

## 9. Accessibility, localisation, and international use

- Screen reader semantics and announcements.
- Keyboard-only operation and focus management.
- High contrast, scalable text, and reduced motion.
- Captions and transcripts for media.
- Localisation tooling and translation extraction.
- Unicode-safe text processing.
- Right-to-left and bidirectional layout.
- Locale-aware dates, numbers, currencies, and sorting.
- International input methods and fonts.

## 10. Developer tools and project infrastructure

- Compiler, linker, runtime, package manager, and version manager.
- Formatter, linter, type checker, documentation generator, and code search.
- Debugger, profiler, tracing, memory inspection, and crash reporter.
- Test runner, mocks, fuzzing, property testing, and benchmark harness.
- Build graph, incremental builds, caching, and reproducible artefacts.
- IDE integrations, language server, refactoring, and code navigation.
- Dependency vulnerability scanning and software bill of materials.
- Project templates and migration tooling.
- Stable diagnostics and machine-readable output for AI agents.

## 11. Enterprise and business software

- Multi-tenant application patterns.
- Role-based and attribute-based access controls.
- Audit trails and compliance-friendly logs.
- Workflow engines and approval processes.
- Reporting, dashboards, and document generation.
- Identity provider integrations and single sign-on.
- Data retention and export tooling.
- High-availability service patterns.
- Managed deployment and policy configuration.

## 12. Education and beginner experience

- Interactive tutorials and guided exercises.
- Visual explanations of variables, memory, functions, and execution.
- Safe practice projects and immediate feedback.
- Beginner mode and advanced mode.
- Error explanations with examples.
- Playground and shareable reproducible examples.
- Project templates for websites, games, apps, and automation.
- Documentation designed for both humans and coding agents.

## 13. Formats, media, and creative technology

- Image, audio, video, font, vector, 3D, and document format integrations.
- Import/export pipelines and metadata preservation.
- Codecs through licensed and maintained libraries.
- Batch processing and GPU acceleration.
- Colour management and high-dynamic-range workflows.
- Timeline, compositing, and media graph APIs.
- Asset provenance and licence tracking.

## 14. Language design goals

- Clear, consistent syntax and excellent diagnostics.
- Optional static typing with inference and gradual adoption.
- Generics, traits, interfaces, and algebraic data types.
- Modules, packages, macros, and compile-time metaprogramming.
- Structured concurrency and cancellation.
- Memory safety and predictable ownership semantics.
- Interoperability without sacrificing type and safety boundaries.
- Stable standard library and semantic versioning.
- Multiple execution targets behind one language specification.

## 15. A realistic platform strategy

Aura should be a language and ecosystem, not an attempt to rewrite every existing product. Integrate with established operating systems, databases, graphics APIs, content tools, model providers, and cloud platforms. Build proprietary Aura components only where they provide a clear advantage and can be maintained and tested well.
