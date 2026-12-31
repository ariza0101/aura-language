# Aura

Aura is an experimental general-purpose programming language. Its first implementation is a readable interpreter written in Python. The long-term goal is a complete language and toolchain for applications, games, interactive 3D, systems, and AI-assisted development.

> **Status:** early foundation. This repository does not yet contain a native compiler, production game engine, GPU backend, or systems runtime. Those are roadmap goals, not current capabilities.

## Quick start

Requires Python 3.10 or newer.

```bash
python -m aura examples/hello.aura
```

Start the REPL with `python -m aura`.

## Example

```aura
let name = "Aura"
print("Hello from " + name + "!")

fn square(value) {
    return value * value
}

print(square(9))

let count = 0
while count < 3 {
    print(count)
    count = count + 1
}
```

## Current foundation

- Variables, reassignment, numbers, strings, booleans, and nil
- Arithmetic, comparisons, and boolean operators
- `if` / `else`, `while`, named functions, calls, and `return`
- Built-ins: `print`, `input`, `len`, `type`, `str`, `int`, `float`, and `range`
- Source-positioned errors, command-line runner, and REPL

## Development

```bash
python -m pip install -e ".[dev]"
pytest
```

See [docs/language.md](docs/language.md) and [ROADMAP.md](ROADMAP.md).

## Engineering principles

1. Build coherent features before expanding the surface area.
2. Test and document every feature.
3. Measure performance instead of making unsupported speed claims.
4. Treat security, reproducible builds, and compatibility as core requirements.

## License

MIT. See [LICENSE](LICENSE).
