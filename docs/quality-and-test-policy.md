# Aura quality and test policy

## Rule: test every change

Every source change, including a one-line fix, must trigger:
1. Syntax/bytecode compilation checks.
2. Dependency consistency checks.
3. The full unit and regression suite.
4. CLI smoke tests.
5. A runnable example check.
6. Relevant integration tests for any external application actually changed.

A failing test must be investigated and fixed. Do not skip, xfail, weaken, delete, or rewrite a test merely to make CI green unless the test is genuinely invalid and the reason is documented.

## Test layers

- Unit: lexer, parser, environments, values, built-ins, runtime semantics.
- Regression: every fixed bug gets a test that fails before the fix and passes after.
- Property/fuzz: parser robustness, malformed input, bounded execution, and value invariants.
- Integration: installed package, CLI, REPL, file execution, editor tooling, and package installation.
- Aura-native tests: run trusted `.aura` test scripts with `aura test`; each file receives a fresh interpreter.
- Cross-version: every supported Python version.
- Domain: browser, game, graphics, Blender, media, audio, GPU, and model-training checks only when a real implementation and test environment exist.
- Documentation: links, code snippets, manifests, and examples remain consistent with implementation.

## Test evidence

Record commit SHA, CI run, test count, Python/app versions, commands, and skipped integrations. A green interpreter suite is not evidence that unimplemented creative tools or game engines work.

## Planned domain gates

Before a game engine is called functional, test deterministic game-loop behavior, input, scene lifecycle, asset import, rendering, collision/physics, save/load, target builds, and performance.

Before a video editor is called functional, test project round trips, timeline edits, media decoding, audio/video sync, effects, export, cancellation, crash recovery, and output validation.

Before a Blender integration is called functional, run Blender background-mode tests that load the actual adapter and create/inspect/export a fixture scene.

Before AI training is called functional, test dataset provenance, split integrity, repeatability, checkpoints, evaluation, privacy boundaries, and inference outputs.
