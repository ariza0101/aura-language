# Claude instructions for Aura

Follow the repository-wide instructions in [AGENTS.md](AGENTS.md) first. Aura's current capabilities are listed in [aura.json](aura.json) and [docs/language.md](docs/language.md). Read [the formal specification](docs/language-specification.md), [AI agent setup](docs/ai-agent-setup.md), and the matching domain skill under `.claude/skills/` before specialist work.

Aura is currently an early Python-hosted tree-walking interpreter, not a native compiler, game engine, Blender replacement, video editor, or AI model trainer. Roblox runtime code must be Luau in Roblox Studio, not Aura. Do not invent missing features or claim catalogue entries are working connectors.

After every code change, run the full validation commands in AGENTS.md, add regression tests, fix failures, and report exact results. Never commit .env files, credentials, tokens, cookies, or private data. If a domain tool such as Roblox Studio, Blender, CapCut, Canva, or a game engine is unavailable, clearly state that it was not tested.
