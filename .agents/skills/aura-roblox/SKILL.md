---
name: aura-roblox
description: Design, build, debug, test, and document Roblox experiences using Roblox Studio, Luau, and verified Roblox development tools. Use for Roblox games, systems, UI, networking, data stores, animation, assets, and publishing workflows.
---

# Roblox game development

## First principle
Roblox experiences run on **Luau** in Roblox Studio. Aura is a separate general-purpose language and is not a drop-in replacement for Luau. Use Luau for scripts that execute inside Roblox; use Aura only for standalone tooling, data processing, generators, or workflows that genuinely run through the Aura interpreter. Never put Aura syntax in a Roblox Script or LocalScript.

## Workflow
1. Inspect the existing place/project, folder layout, Rojo project file, and current scripts before changing anything.
2. Identify the execution context: server Script, client LocalScript, ModuleScript, plugin, or external build tool.
3. Separate server-authoritative gameplay, client presentation, shared modules, and data/configuration.
4. Use typed Luau where it improves reliability. Prefer small ModuleScripts and clear service boundaries.
5. Validate remote inputs on the server. Never trust client-provided currency, inventory, damage, permissions, or progression.
6. Use DataStoreService safely: handle failures, retries with limits, schema versions, and budget constraints. Never store secrets in source.
7. Use RemoteEvents/RemoteFunctions with explicit validation, rate limits, and clear ownership.
8. Use CollectionService tags, Attributes, and reusable components when they simplify project structure.
9. Profile before optimising. Check memory, network traffic, physics, rendering, and server/client frame time.
10. Test in Studio with server and multiple clients when multiplayer behaviour matters. Do not claim a live publish or live-service test unless performed.

## Tool ecosystem
- Roblox Studio and Creator Hub are the source of truth for engine APIs.
- Rojo can synchronise filesystem projects with Studio.
- Wally manages Luau packages; Aftman/Foreman manage command-line tools.
- StyLua formats Luau; Selene lints it; Luau LSP supports editor intelligence.
- Remodel, Lune, rbx-dom, rbxcloud and Open Cloud may support asset/project automation; verify their current interfaces and permissions before use.
- TestEZ and Roblox Studio test tooling can support automated tests.
- Roblox Creator Store assets/plugins are third-party content: inspect source, permissions, ownership, and licence before use.

## Quality and safety
- Avoid free-model backdoors and unreviewed plugins.
- Do not insert arbitrary remote code loaders.
- Keep API keys and Open Cloud credentials outside the repository and logs.
- Never commit .env files, cookies, session tokens, private place files, or personal data.
- Use least privilege and explicit confirmation before publishing, deleting, or changing live experiences.
- Respect Roblox Community Standards, Terms, age-appropriate design, and intellectual-property rights.

## Delivery checklist
Provide the file tree, scripts changed, setup steps, test plan, expected Studio output, and limitations. Include server/client placement for every script. If Studio or an external CLI is unavailable, say it was not run.
