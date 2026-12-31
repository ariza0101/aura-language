# Aura AI-first language and agent ecosystem

## Mission

Aura should be easy for people to learn and unusually practical for AI coding agents. An agent should be able to understand an Aura project, create features, run the project, inspect errors, test changes, debug behaviour, and deliver a working result through stable, documented tools.

This is a design target. The current Aura 0.1 interpreter does not yet implement these capabilities.

## 1. Make Aura learnable by AI systems

- Publish a precise language specification with grammar, operator precedence, type rules, scoping, error behaviour, standard-library contracts, and version compatibility.
- Keep syntax regular and composable; avoid unnecessary aliases and surprising implicit conversions.
- Provide a machine-readable language manifest: language version, grammar version, supported targets, feature flags, standard-library version, and project capabilities.
- Provide JSON schemas for project files, compiler diagnostics, build results, test results, debugger events, asset metadata, and engine/editor commands.
- Maintain a canonical standard-library API reference with signatures, examples, side effects, errors, and platform availability.
- Ship small, focused examples and complete reference projects for websites, APIs, tools, games, animation, and AI applications.
- Provide an official corpus of compile/run/test examples that can be used to evaluate coding agents.
- Keep examples versioned and automatically tested so model training and retrieval do not learn obsolete APIs.
- Provide migration guides and deprecation windows for language changes.
- Make error messages actionable: stable diagnostic codes, source spans, likely causes, and safe suggested fixes.

## 2. Aura Agent Interface (AAI)

Design a stable local interface that coding agents can use without scraping terminal text.

Planned capabilities:
- Inspect project structure, manifest, dependencies, target platforms, and engine version.
- Search symbols, definitions, references, types, assets, scenes, routes, and tests.
- Read structured compiler, linter, formatter, type-checker, and test diagnostics.
- Create and edit source files through normal project tools.
- Run a formatter and linter.
- Build a selected target and receive structured success/failure results.
- Run unit, integration, browser, visual-regression, performance, and game tests.
- Launch a development server or game preview.
- Inspect runtime logs, stack traces, crash reports, and profiler summaries.
- Query scene graphs, object hierarchies, animation tracks, materials, shaders, and asset references.
- Capture screenshots or frames for visual review where supported.
- Control editor operations through explicit, permissioned commands.
- Generate project documentation and API summaries.

Possible transports: language server protocol for editor intelligence; a versioned JSON-RPC interface for build/test/debug tools; optional MCP adapters for agent tool ecosystems. Keep the core interface transport-neutral.

## 3. AI model integration framework

Aura AI should help developers build AI-powered products, not require a specific model provider.

- Provider adapters for hosted and local models.
- Unified text, structured-output, image, audio, and multimodal request APIs where providers support them.
- Streaming responses and cancellation.
- Tool/function calling with typed schemas and explicit permissions.
- Conversation/session state with pluggable storage.
- Embeddings, chunking, retrieval, vector-store adapters, and hybrid search.
- Reranking and citation/source tracking.
- Agent loops with step budgets, timeouts, cancellation, and audit logs.
- Prompt templates, versioning, evaluation datasets, and regression tests.
- Model routing by capability, latency, cost, privacy, and availability.
- Local inference integration where hardware and model licences permit.
- Fine-tuning and model-training workflow integrations where supported by the provider.
- Safety filters, content boundaries, input validation, output validation, and human approval gates.
- Secret management: keys must not be committed or exposed to browser clients.
- Observability for token usage, latency, failures, and estimated cost without logging sensitive content by default.

## 4. AI-assisted development workflow

An agent should be able to:
1. Read the Aura project manifest and docs.
2. Understand the target outcome and inspect existing code.
3. Propose a plan and identify risky or destructive changes.
4. Implement a small coherent change.
5. Format, type-check, build, and test.
6. Launch a preview when available.
7. Inspect logs and visual output.
8. Fix regressions and rerun checks.
9. Summarise changed files, tests, limitations, and next steps.

Support both human-led and agent-led workflows. Destructive actions, publishing, payments, account access, and external side effects must require explicit authorisation.

## 5. AI coding-agent quality programme

- Maintain benchmark tasks with hidden tests and expected outcomes.
- Score correctness, test quality, security, maintainability, runtime performance, accessibility, and visual fidelity separately.
- Include tasks that require debugging an existing project, not only generating greenfield code.
- Test multiple model families and versions without assuming any one is best.
- Track failures and add regression tasks.
- Publish reproducible evaluation harnesses and clearly state what each score measures.
- Never claim Aura is the best language for AI coding without independent evidence.

## 6. Security and trust

- Treat generated code and external tool output as untrusted.
- Use capability-based permissions for filesystem, network, process, camera, microphone, editor, and deployment access.
- Provide isolated build/test execution and resource limits.
- Require explicit approval for deployment, purchases, account changes, destructive edits, and publishing.
- Scan dependencies, lock versions, verify package integrity, and support software bills of materials.
- Keep credentials in OS or managed secret stores.
- Add audit logs and reproducible build metadata.
- Make sandbox boundaries explicit; the current Python interpreter is not a sandbox.

## 7. Developer experience

- Aura CLI with init, run, build, test, fmt, lint, check, doc, add, update, publish, and clean commands.
- Official editor integrations and language server.
- Debugger with breakpoints, stepping, watches, stack frames, and variable inspection.
- Formatter, linter, refactoring tools, code navigation, autocomplete, and inline diagnostics.
- Project templates, tutorials, API docs, examples, and a searchable knowledge base.
- Cross-platform installation and version manager.
- Deterministic dependency resolution and lockfiles.
- Clear error messages and a beginner-friendly learning path.

## Completion rule

These are goals, not current features. Each item becomes implemented only after code, tests, documentation, security review where relevant, and working examples exist.
