# Aura

Aura is an experimental general-purpose programming language designed with two ambitions: make it approachable for people, and make it precise and tool-friendly for AI coding agents. The long-term vision spans AI-powered applications, polished websites, games, animation, 3D creation, modding, and high-performance native software.

> **Current status:** early interpreter foundation. The current release is a small Python-hosted tree-walking interpreter. The compiler, AI agent interface, web framework, game engine, 3D editor, and modding platform described in the roadmap are not implemented yet.

## Start

Requires Python 3.10 or newer.

```bash
python -m aura examples/hello.aura
python -m aura
```

## Example

```aura
let name = "Aura"
print("Hello from " + name + "!")

fn square(value) {
    return value * value
}

print(square(9))
```

## Current foundation

- Variables, numbers, strings, booleans, and nil
- Arithmetic, comparisons, and boolean operators
- If/else, while loops, functions, recursion, and closures
- Starter built-ins, command-line runner, and interactive shell

## The bigger vision

- **AI-first language:** formal specs, machine-readable APIs, structured diagnostics, and agent tools to inspect, build, test, debug, and preview projects.
- **Aura AI:** provider-neutral model APIs, streaming, tool calling, retrieval, local-model adapters, evaluation, and safe agent orchestration.
- **Web platform:** accessible responsive UI, frontend components, backend APIs, databases, real-time apps, browser testing, and deployment.
- **Game and 3D platform:** 2D/3D rendering, physics, animation, inverse kinematics, rigging, modelling pipelines, multiplayer, editor tools, and profiling.
- **Modding and creator tools:** versioned mod APIs, asset pipelines, scripting, permissions, sandboxing, packaging, and Roblox-style creator workflows.
- **Native performance:** bytecode VM, native compiler, optimisation, concurrency, SIMD, GPU integration, and cross-platform builds.

Read the detailed specifications:
- [AI-first language and agent ecosystem](docs/ai-first-ecosystem.md)
- [Web application platform](docs/web-platform.md)
- [Games, 3D, animation, and modding](docs/game-3d-animation-modelling.md)
- [Language reference](docs/language.md)
- [Architecture](docs/architecture.md)
- [Roadmap](ROADMAP.md)

## Development

```bash
python -m pip install -e ".[dev]"
python -m pytest -q
python -m aura examples/hello.aura
```

Aura is being built incrementally. A planned capability is not considered implemented until working code, tests, documentation, and examples exist. Performance and production-readiness claims require reproducible evidence.

## License

MIT. See [LICENSE](LICENSE).
