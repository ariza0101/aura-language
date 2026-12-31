# Contributing to Aura

Thanks for helping build Aura. The project is experimental, so correctness and clear design matter more than adding many features quickly.

## Before changing code

- Read `README.md`, `docs/language.md`, and `docs/architecture.md`.
- Check `ROADMAP.md` so planned work is not mistaken for implemented work.
- Keep language behaviour explicit and add tests for new syntax or runtime behaviour.

## Development setup

```bash
python -m pip install -e ".[dev]"
python -m pytest -q
python -m aura examples/hello.aura
```

## Pull requests

A good change includes a focused implementation, regression tests, documentation, and a clear explanation of compatibility impact. Performance claims should include reproducible benchmarks and comparison methodology. Security-sensitive changes need a threat model and tests.

## Language design

Avoid adding syntax only for novelty. Prefer a small number of orthogonal features with predictable semantics. Do not expose Python implementation details as permanent Aura language guarantees without discussion.
