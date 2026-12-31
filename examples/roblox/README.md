# Roblox starter example (Luau, not Aura)

This is a small, server-authoritative Roblox starter project. Roblox executes **Luau** scripts inside Roblox Studio; it does not execute Aura source files. This example is included so Aura's Roblox skill can guide real Roblox project work without confusing the two languages.

## Requirements

- Roblox Studio.
- Rojo CLI if you want to sync this folder from your filesystem.
- Optional: StyLua, Selene, Luau LSP, and TestEZ for formatting, linting, editor support, and tests.

## Project layout

- `default.project.json` — Rojo DataModel mapping.
- `src/ReplicatedStorage/Shared/GameConfig.luau` — shared, non-secret settings.
- `src/ServerScriptService/Services/Leaderstats.server.luau` — server-owned player stats.
- `src/ServerScriptService/Services/CollectibleService.server.luau` — server-side collectible handling with distance and cooldown checks.
- `src/StarterPlayer/StarterPlayerScripts/Welcome.client.luau` — client-only welcome output.

## Run with Rojo

From this directory, after installing Rojo separately:

```bash
rojo serve
```

Connect Roblox Studio to the local Rojo server using the Rojo Studio plugin. Alternatively, build a place file:

```bash
rojo build default.project.json --output AuraRobloxStarter.rbxlx
```

Open the resulting file in Studio and press Play. Create a `Workspace/Collectibles` folder and place Parts inside it. Each collectible Part needs a `ProximityPrompt` child. The server script awards one coin and removes the collectible when the server validates the interaction.

## Security and production notes

- The server owns score changes; the client never sends an amount to award.
- The server checks character distance and applies a cooldown.
- This is a teaching starter, not a complete economy, persistence system, anti-cheat solution, or production game.
- Stats reset when a player leaves. Add DataStore persistence only with schema versioning, failure handling, budget awareness, and tests.
- Never add API keys, Open Cloud tokens, cookies, or private data to the project.
- Review every third-party model and plugin; do not blindly trust free models.

## Validation

The repository's Python tests validate the Rojo project JSON and important source invariants. They do not run Roblox Studio or prove that a live experience works. Test in Studio with server and multiple clients before publishing.
