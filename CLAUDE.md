# Claude instructions for Aura

Follow the repository-wide instructions in [AGENTS.md](AGENTS.md) first. Aura's current capabilities are listed in [aura.json](aura.json) and [docs/language.md](docs/language.md).

Aura is currently an early Python-hosted tree-walking interpreter, not a native compiler, game engine, Blender replacement, video editor, or AI model trainer. Do not invent missing features.

After every code change, run the full validation commands in AGENTS.md, add regression tests, fix failures, and report exact results. If a domain tool such as Blender is unavailable, clearly state that it was not tested.
