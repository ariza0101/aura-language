# GitHub Copilot instructions for Aura

Follow [AGENTS.md](../AGENTS.md) for repository-wide engineering rules. Read [aura.json](../aura.json) for the current machine-readable capability manifest and [docs/language.md](../docs/language.md) plus [the formal specification](../docs/language-specification.md) for Aura syntax. Load the relevant skill from `.github/skills/`: aura-language, aura-roblox, game-development, blender-3d, media-production, visual-design, study-learning, software-quality, web-app-development, or ai-tooling.

Aura is currently an early Python-hosted tree-walking interpreter. Do not assume roadmap items are implemented. Roblox runtime scripts use Luau in Roblox Studio, not Aura. Never commit .env files, API keys, tokens, cookies, or private data. Every change needs tests, docs, and a runnable example where appropriate. Run the complete validation workflow after every change and fix regressions rather than suppressing tests.
