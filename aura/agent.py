"""Install Aura's shared instructions into coding-agent workspaces."""
from __future__ import annotations

import argparse
from pathlib import Path
import sys

from .skills import load_skill

SKILL_GUIDE = """---
name: aura-language
description: Write, explain, test, and maintain programs in the Aura programming language. Use when a task mentions Aura, .aura files, or this Aura repository.
---

# Aura language skill

## Discover Aura-native specialist skills
Run `python -m aura skill list` to discover the 45 Aura-authored skill packs. Before a domain task, inspect the closest match with `python -m aura skill show SKILL_ID --json` and follow its workflow and guardrails. The packs are source files under `aura/skillpacks/`; they are portable guidance and do not grant tools or permissions.

## Learn the actual language before coding
Read the repository's docs/language.md, docs/language-specification.md, aura.json, and tests/test_language.py. The formal specification documents the current implemented semantics. Check examples/collections.aura,
examples/game_inventory.aura, examples/media_timeline.aura, and examples/modules/main.aura. The checked-in
interpreter and tests are authoritative; roadmap documents are not implementation.

## Runtime
Aura currently runs on a Python 3.10+ tree-walking interpreter.

- Run a file: python -m aura path/to/file.aura (relative imports resolve from the file)
- Run the module example: python -m aura examples/modules/main.aura
- Browse integrations: python -m aura apps list
- Inspect an integration: python -m aura apps show blender
- Learn Aura: read docs/learn-aura.md and run examples/academy/01-hello.aura through 12-leaderboard.aura
- Check runtime: python -m aura doctor
- Interactive shell: python -m aura
- Install package: python -m pip install "git+https://github.com/ariza0101/aura-language.git"
- Parse without executing: python -m aura check path/to/file.aura
- Run Aura tests: python -m aura test
- Run repository tests: python -m pytest -q

## Implemented language basics
- Values: integers, floats, strings, booleans, nil, arrays, and maps.
- Variables: let name = expression; reassign existing names with name = expression.
- Operators: + - * / %, comparisons, and/or/not/!.
- Control flow: if/elif/else, match/case, while, for name in iterable, break, continue, try/catch/finally, and throw.
- Functions: fn name(parameters) { ... }, return, recursion, and closures.
- Modules: `import "relative.aura" as alias`; module namespaces support member access such as `alias.value`.
- Arrays: [value, ...], zero-based indexing, nested indexing, indexed assignment.
- Maps: {key: value, ...}, key indexing, adding/replacing entries with indexed assignment, and `delete(map, key)` for removal.
- Built-ins: print, input, len, type, str, int, float, range, abs, min, max,
  assert, floor, ceil, round, sum, all, any, sqrt, append, pop, keys, values, has, and delete.

## Module system
Imports must use quoted `.aura` paths relative to the importing file. Each module has an isolated environment; its top-level user names are exposed through the alias. Module functions retain their module scope. Imports are cached per interpreter and circular imports are rejected. Absolute paths are rejected, but relative parent-directory segments are allowed. Imports execute source code and are not a sandbox. Use the CLI or `Interpreter.run_file`; in-memory `run(source)` has no import location.

## Learn Aura step by step
Read docs/learn-aura.md and execute every lesson in examples/academy/. Start with 01-hello.aura, then values, decisions, loops, functions, collections, and the mini projects through 12-leaderboard.aura. Do not skip running the examples.

## Apps and integrations
Use `python -m aura apps list`, `python -m aura apps list --search TERM --json`, and `python -m aura apps show ID` to inspect the 526-entry directory. Read docs/apps-plugins-connectors.md. Create and validate manifests with `aura plugin init|validate` and `aura connector init|validate`; consult docs/plugin-and-connector-development.md and schemas/. These commands only scaffold and validate metadata: they do not load plugins, install apps, or call external connectors. Status labels are authoritative: an external app or planned adapter is not a working Aura connector.

## Aura-native skill library
Run `python -m aura skill list` and inspect the matching pack with `python -m aura skill show SKILL_ID --json`. The 45 source-authored packs cover Aura, AI, application engineering, data, science, learning, games, 3D, robotics, and creative production. Treat them as guidance; verify real tool availability and current implementation.

## Specialist skills
Use the relevant installed skill before domain work: aura-roblox, game-development, blender-3d, media-production, visual-design, study-learning, software-quality, web-app-development, and ai-tooling. Roblox runtime scripts must be Luau in Roblox Studio; Aura is not a Roblox scripting language. Use the real target application's API and versioned docs for Blender, game engines, CapCut, Premiere, After Effects, DaVinci Resolve, Canva, Photoshop, and other external tools. A catalogue entry is discovery metadata, not a working connector.

## Privacy and secret protection
Never commit .env files, API keys, tokens, passwords, cookies, private keys, or personal data. Do not paste secrets into prompts, source files, fixtures, or logs. Use environment variables or a secure secret manager, redact sensitive output, and ask before uploading private code/assets to external services. Instructions are not a security boundary.

## Small valid example
```aura
let inventory = ["key", "potion"]
append(inventory, "torch")
let player = {"name": "Ari", "score": 12}
player["score"] = player["score"] + 1

for item in inventory {
    print(item)
}
print(player["name"], player["score"])
```

## Syntax rules
- Comments begin with #.
- Statements are separated by a newline or semicolon.
- Blocks use braces.
- Arrays use square brackets; maps use key: value pairs inside braces.
- Functions use fn, not Python's def.
- Variables are introduced with let; assignment updates an existing variable.
- Use only syntax that the current language reference and tests demonstrate.

## Engineering requirements
1. Inspect implementation and tests before editing.
2. Make one coherent, complete change at a time.
3. Add tests for normal behavior, invalid input, edge cases, and regressions.
4. Add a runnable .aura example and update docs for user-facing syntax.
5. Run compileall, pip check, the full pytest suite, CLI help, doctor, and relevant examples.
6. Fix failures; never skip tests or claim unrun tests passed.
7. Clearly distinguish implemented behavior from roadmap goals.

## Not implemented
Classes, package management, static type checking, a bytecode VM, native compiler,
language server, game engine, Blender integration, video editor, and AI model
training are not implemented by this runtime. Game-inventory and media-timeline
examples demonstrate ordinary data logic only. Do not claim they create or edit
games, videos, Blender scenes, or trained models.

## Licensing and project policies
The repository currently uses the MIT License. Read LICENSE, docs/legal-and-release-policy.md, SECURITY.md, THIRD_PARTY_NOTICES.md, and TRADEMARKS.md before making release, dependency, asset, or security claims. The MIT licence does not grant rights to third-party products/assets or guarantee immunity from legal claims. The Aura name has not been trademark-cleared.

## Safety and execution
The interpreter is not a security sandbox. Do not run untrusted programs as if
they were isolated. Do not invent APIs for unavailable integrations.
"""

DOMAIN_SKILLS: dict[str, str] = {"aura-roblox":"---\nname: aura-roblox\ndescription: Design, build, debug, test, and document Roblox experiences using Roblox Studio, Luau, and verified Roblox development tools. Use for Roblox games, systems, UI, networking, data stores, animation, assets, and publishing workflows.\n---\n\n# Roblox game development\n\n## First principle\nRoblox experiences run on **Luau** in Roblox Studio. Aura is a separate general-purpose language and is not a drop-in replacement for Luau. Use Luau for scripts that execute inside Roblox; use Aura only for standalone tooling, data processing, generators, or workflows that genuinely run through the Aura interpreter. Never put Aura syntax in a Roblox Script or LocalScript.\n\n## Workflow\n1. Inspect the existing place/project, folder layout, Rojo project file, and current scripts before changing anything.\n2. Identify the execution context: server Script, client LocalScript, ModuleScript, plugin, or external build tool.\n3. Separate server-authoritative gameplay, client presentation, shared modules, and data/configuration.\n4. Use typed Luau where it improves reliability. Prefer small ModuleScripts and clear service boundaries.\n5. Validate remote inputs on the server. Never trust client-provided currency, inventory, damage, permissions, or progression.\n6. Use DataStoreService safely: handle failures, retries with limits, schema versions, and budget constraints. Never store secrets in source.\n7. Use RemoteEvents/RemoteFunctions with explicit validation, rate limits, and clear ownership.\n8. Use CollectionService tags, Attributes, and reusable components when they simplify project structure.\n9. Profile before optimising. Check memory, network traffic, physics, rendering, and server/client frame time.\n10. Test in Studio with server and multiple clients when multiplayer behaviour matters. Do not claim a live publish or live-service test unless performed.\n\n## Tool ecosystem\n- Roblox Studio and Creator Hub are the source of truth for engine APIs.\n- Rojo can synchronise filesystem projects with Studio.\n- Wally manages Luau packages; Aftman/Foreman manage command-line tools.\n- StyLua formats Luau; Selene lints it; Luau LSP supports editor intelligence.\n- Remodel, Lune, rbx-dom, rbxcloud and Open Cloud may support asset/project automation; verify their current interfaces and permissions before use.\n- TestEZ and Roblox Studio test tooling can support automated tests.\n- Roblox Creator Store assets/plugins are third-party content: inspect source, permissions, ownership, and licence before use.\n\n## Quality and safety\n- Avoid free-model backdoors and unreviewed plugins.\n- Do not insert arbitrary remote code loaders.\n- Keep API keys and Open Cloud credentials outside the repository and logs.\n- Never commit .env files, cookies, session tokens, private place files, or personal data.\n- Use least privilege and explicit confirmation before publishing, deleting, or changing live experiences.\n- Respect Roblox Community Standards, Terms, age-appropriate design, and intellectual-property rights.\n\n## Delivery checklist\nProvide the file tree, scripts changed, setup steps, test plan, expected Studio output, and limitations. Include server/client placement for every script. If Studio or an external CLI is unavailable, say it was not run.\n","game-development":"---\nname: game-development\ndescription: Plan, implement, test, profile, and ship games across Roblox, Godot, Unity, Unreal, Bevy, web, and custom engines. Use for gameplay systems, architecture, tools, assets, builds, and multiplayer.\n---\n\n# Game development workflow\n\n## Choose the real target\n- Roblox: Luau + Roblox Studio.\n- Godot: GDScript or C# according to the project.\n- Unity: C# and Unity packages.\n- Unreal: C++ and Blueprints.\n- Bevy: Rust.\n- Web games: TypeScript/JavaScript and the selected framework.\n- Aura: use only for standalone logic and tooling supported by the current interpreter. It is not a game engine.\n\nRead the engine's project files and official versioned docs before writing code. Never translate a script into Aura just because this repository is named Aura.\n\n## Build in vertical slices\n1. Confirm target engine/version, platforms, input, camera, save model, multiplayer model, and performance budget.\n2. Implement one playable loop before building broad systems.\n3. Keep gameplay state, presentation, input, persistence, and networking separate.\n4. Add deterministic tests for pure logic; add engine integration tests for scene/physics/network behaviour.\n5. Build an asset pipeline with source files, import settings, naming, versioning, and reproducible exports.\n6. Profile representative scenes on target hardware. Measure frame time, memory, draw calls, loading, and network use.\n7. Automate builds and smoke tests; retain logs and build artefacts.\n8. Document controls, configuration, dependencies, and how to reproduce the build.\n\n## Production systems\nConsider input remapping, accessibility, save migrations, localisation, audio mixing, settings, telemetry privacy, crash reporting, anti-cheat boundaries, matchmaking, patching, and platform certification where relevant.\n\n## Security\nTreat clients as untrusted in multiplayer. Validate all authoritative actions on servers. Do not store secrets in source or commit private assets. Ask before publishing, deleting, spending money, or modifying live services.\n\n## Honesty\nA catalogue listing does not mean Aura controls an engine. Only claim a build, scene, export, or runtime test when that tool actually ran. Distinguish prototype, vertical slice, beta, and release.\n","blender-3d":"---\nname: blender-3d\ndescription: Create and automate Blender 3D scenes, modelling, materials, rigs, animation, geometry nodes, rendering, and asset pipelines using Blender's real Python API.\n---\n\n# Blender and 3D production\n\n## Runtime truth\nBlender automation uses Blender's Python API (`bpy`) executed by Blender, not the Aura interpreter. Aura currently has no built-in bpy bridge. If Blender is installed, use its background mode or an approved add-on/script workflow; otherwise provide a reproducible Blender Python script and state it was not executed.\n\n## Workflow\n1. Inspect the .blend file, Blender version, render engine, units, colour management, and linked assets.\n2. Preserve the source file. Work on a copy or save a versioned output.\n3. Build reusable collections, named objects, materials, modifiers, rigs, and node groups.\n4. Prefer non-destructive modifiers and procedural Geometry Nodes where appropriate.\n5. Validate object transforms, mesh normals, UVs, materials, texture paths, rig weights, animation actions, and scene scale.\n6. Set render engine, resolution, frame range, samples, denoising, colour management, and output paths explicitly.\n7. Run a low-cost preview before a final render. Check missing assets and render logs.\n8. Export with explicit formats, axis conventions, scale, applied transforms, and texture packing rules.\n\n## Automation\nUse `bpy` APIs documented for the installed Blender version. Make scripts idempotent where practical, check whether objects exist before replacing them, and avoid destructive scene-wide operations. Never overwrite the only source file.\n\n## Asset and privacy hygiene\nTrack licences and attribution for models, textures, HDRIs, fonts, and add-ons. Do not package assets with unclear rights. Keep credentials and private client files out of scripts and logs.\n\n## Delivery\nInclude the .blend output or script, Blender version, required add-ons, run command, export settings, and validation performed. Do not claim a render completed unless Blender actually rendered it.\n","media-production":"---\nname: media-production\ndescription: Plan and execute video editing, motion graphics, audio, streaming, clipping, colour, compositing, and delivery workflows using CapCut, Premiere, After Effects, DaVinci Resolve, FFmpeg, OBS, and related tools.\n---\n\n# Media production workflow\n\n## Choose the correct application\n- CapCut: fast social edits, captions, templates, mobile/desktop timelines.\n- Premiere Pro: editorial timelines, multicam, audio/video finishing.\n- After Effects: motion graphics, compositing, title animation, VFX.\n- DaVinci Resolve/Fusion: editing, colour, audio post, compositing.\n- Blender: 3D animation and compositing.\n- FFmpeg: reproducible transcodes, proxies, trims, muxing, and batch media operations.\n- OBS: recording and live production.\n- Audacity/DAWs: audio cleanup and sound design.\n\nAura does not currently edit media itself. Use the actual target app or its documented scripting/CLI interface. Never invent menu items, APIs, plugin access, or export controls.\n\n## Editing brief\nBefore editing, identify the reference, target platform/aspect ratio, duration, frame rate, resolution, audio requirements, captions, delivery codec, and whether the source must remain untouched.\n\n## Editorial process\n1. Watch/listen to the entire source and identify story beats.\n2. Build a shot/beat map with source timecodes and purpose.\n3. Select footage for pacing, continuity, clarity, and rights.\n4. Assemble a rough cut before effects.\n5. Design transitions, speed changes, typography, overlays, sound design, and colour as a coherent system.\n6. Mix dialogue, music, and effects so speech remains clear and platform-safe.\n7. Add accurate captions and check spelling, safe areas, and readability.\n8. Export a review version, inspect it end-to-end, then export delivery settings.\n9. Preserve project files and source media; never overwrite originals.\n\n## Technical QA\nCheck black/frozen frames, dropped frames, audio clipping, sync, colour shifts, missing fonts/media, incorrect aspect ratio, caption timing, and codec compatibility. Use FFprobe/MediaInfo to inspect outputs when available.\n\n## Rights and privacy\nUse only footage, music, fonts, logos, and templates the user owns or is licensed to use. Do not remove attribution or watermarks to disguise ownership. Do not upload private footage to cloud services without permission. Keep API keys and client files out of project exports.\n\n## Report honestly\nList source clips, edits, effects, export settings, and QA performed. If the editing app is unavailable, provide an actionable edit decision list or script; do not claim the video was rendered.\n","visual-design":"---\nname: visual-design\ndescription: Create graphics, images, UI, thumbnails, brand systems, presentations, and design assets using Canva, Photoshop, Illustrator, Affinity, Figma, Krita, and related tools.\n---\n\n# Visual design workflow\n\n## Match tool to output\n- Canva: quick layouts, social posts, presentations, documents, and templates.\n- Photoshop/Affinity Photo/GIMP: raster photo editing and compositing.\n- Illustrator/Affinity Designer/Inkscape: vector illustration and logos.\n- Figma/Penpot: UI, prototypes, design systems, and collaboration.\n- Krita/Procreate: digital painting and illustration.\n- Spline/Blender: 3D visuals.\n- Aura: currently a programming language, not an image editor or design canvas.\n\n## Design process\n1. Identify audience, purpose, platform, dimensions, required copy, and deliverable format.\n2. Gather only approved brand assets and references.\n3. Establish hierarchy, grid, spacing, type scale, colour palette, contrast, and consistent components.\n4. Create a first composition, check at actual display size, then refine alignment and readability.\n5. Check accessibility: contrast, legibility, text alternatives, and colour-independent meaning.\n6. Export correct dimensions, colour profile, transparency, and file format.\n7. Keep editable source files where the target tool supports them.\n\n## Image generation and editing\nUse image-generation tools only when the user asks for a new or edited image. Preserve identity and important source details when editing user-provided material. Do not invent logos or claim official brand approval. Never imitate a living artist's exact style; describe general visual characteristics instead.\n\n## Rights and privacy\nUse licensed fonts, images, icons, templates, and stock assets. Keep private client assets local unless upload is authorised. Do not embed credentials, personal data, or confidential project information in artwork or metadata.\n\n## Delivery\nState which app/file format was used, dimensions, editable source availability, fonts/assets, and what was actually tested.\n","study-learning":"---\nname: study-learning\ndescription: Teach programming and school subjects with explanations, guided practice, worked examples, revision plans, quizzes, and accessible study materials.\n---\n\n# Study and learning workflow\n\n## Teach for understanding\n1. Identify the learner's subject, level, curriculum, and exact learning objective from available context.\n2. Explain one concept at a time in clear age-appropriate language.\n3. Show a short worked example, then give a similar practice question.\n4. Ask the learner to attempt the next step when useful; give hints before revealing a full solution if requested.\n5. Explain why an answer is correct and how to present it clearly in an exam.\n6. Build revision notes, flashcards, practice tests, and answer keys from original wording.\n7. Adapt difficulty using the learner's demonstrated understanding, not assumptions.\n\n## Programming education\nTeach Aura from the checked-in language reference and runnable Academy examples. Never invent syntax. When teaching Roblox, use Luau for code that runs in Roblox Studio and explain the distinction from Aura.\n\n## Academic integrity\nHelp learners understand, practise, and improve their own work. Do not claim a learner completed work they did not do. Do not fabricate citations or textbook quotations. Follow assessment rules and provide learning support rather than facilitating cheating on live tests.\n\n## Study resources\nUse trustworthy curriculum-aligned sources, show dates for time-sensitive information, and distinguish facts from interpretation. Keep study plans realistic and include breaks and review.\n","software-quality":"---\nname: software-quality\ndescription: Review code, design test plans, automate tests, debug regressions, assess security, and prepare reliable releases for Aura and its projects.\n---\n\n# Software quality and release engineering\n\n## Test pyramid\n- Unit-test deterministic functions and parser/runtime semantics.\n- Add property-based tests for parsers, serializers, and data structures.\n- Add integration tests for filesystem, network, database, editor, and engine boundaries.\n- Add end-to-end tests for user workflows.\n- Add performance benchmarks for representative workloads.\n- Keep regression tests for every fixed bug.\n\n## Debugging\nReproduce the failure, capture exact versions and logs, reduce to a minimal case, locate the root cause, add a failing test, fix it, and rerun the focused and full suites. Never delete a test merely because it fails.\n\n## Security review\nValidate untrusted inputs and paths. Apply least privilege, explicit user approval for destructive actions, secure secret storage, dependency scanning, and clear audit logs. Never execute untrusted plugin code inside the current Aura interpreter and call it sandboxed.\n\n## Release gates\nRequire passing supported-version CI, package installation smoke tests, docs/examples checks, dependency review, SBOM, licence audit, secret scan, platform build checks, and a rollback plan. For a security-sensitive release, obtain independent review.\n\n## Honest reporting\nSeparate test execution from static checks. Report exact test counts and environments. If external software, GPU, network service, or platform was not available, mark it untested. Never fabricate performance or compatibility results.\n","web-app-development":"---\nname: web-app-development\ndescription: Build and maintain websites, APIs, desktop apps, mobile apps, databases, deployment pipelines, and integrations with clear architecture and automated tests.\n---\n\n# Application development\n\n## Inspect before choosing a stack\nRead the repository's package manifests, framework version, existing conventions, deployment target, and tests. Do not replace the stack without a reason.\n\n## Architecture\nSeparate UI, domain logic, persistence, API boundaries, and configuration. Validate input at trust boundaries. Define error handling, logging, migrations, authentication, authorisation, and accessibility.\n\n## Frontend\nUse semantic HTML, responsive layouts, keyboard navigation, accessible labels, loading/error/empty states, and component-level tests. Avoid shipping secrets in browser bundles.\n\n## Backend and data\nUse parameterised queries, schema migrations, explicit transactions, least-privilege service accounts, rate limits, and safe error messages. Never log passwords, tokens, session cookies, or personal data unnecessarily.\n\n## Deployment\nUse reproducible builds, pinned dependencies, environment-specific configuration, health checks, rollback plans, and monitoring. Confirm before deploying, deleting data, changing DNS, or incurring charges.\n\n## Aura\nUse Aura for code that the current interpreter actually supports. It is not a web framework or production application platform yet; do not invent imports, HTTP libraries, classes, or async syntax.\n","ai-tooling":"---\nname: ai-tooling\ndescription: Integrate AI coding agents, model APIs, local inference tools, retrieval systems, and evaluation pipelines while protecting credentials and user data.\n---\n\n# AI tooling and agent integration\n\n## Separate model, harness, and tools\nA model generates responses; an agent harness loads instructions and manages context; tools/connectors perform actions. Aura's skills teach compatible agents but do not install models, grant accounts, or bypass provider permissions.\n\n## Integrations\nUse official SDKs and current documentation for each provider. Keep provider-specific code behind small adapters. Define timeouts, retries, rate limits, error mapping, token budgets, and telemetry privacy. Test with mocked responses and opt-in live smoke tests.\n\n## Data and evaluation\nUse only data with clear rights and provenance. Remove secrets and personal data. Keep train, validation, and held-out evaluation sets separate. Record model/version, prompt, parameters, and evaluation method. Never claim an agent was trained or benchmarked without actually running that process.\n\n## Secret protection\nNever hard-code API keys, access tokens, cookies, or passwords. Use environment variables or the host's secret manager; exclude .env files from version control; redact credentials from logs and test fixtures. If a credential is accidentally committed, revoke/rotate it immediately and remove it from history using the provider's documented process.\n\n## Safety and approvals\nRequire user confirmation before external writes, deployments, purchases, destructive changes, or publishing. Minimise permissions and external data transfer. Do not send private code or data to an AI provider without authorisation.\n"}


# Expose every Aura-authored skill pack as a native Agent Skill for providers
# that support the standard skill-directory convention.
def _native_skill_content(skill_id: str) -> str:
    item = load_skill(skill_id)
    workflow = "\n".join(
        f"{index}. {step}" for index, step in enumerate(item["workflow"], 1)
    )
    guardrails = "\n".join(f"- {rule}" for rule in item["guardrails"])
    return (
        f"---\nname: {item['id']}\ndescription: {item['summary']}. Use when a task matches {item['title'].lower()}.\n---\n\n"
        f"# {item['title']}\n\n{item['summary']}.\n\n"
        f"## Workflow\n{workflow}\n\n"
        f"## Guardrails\n{guardrails}\n\n"
        "## Verification\n"
        "Inspect the actual project and available tools before acting. Follow current official documentation for external products. "
        "Run relevant tests and report exactly what was verified. Do not claim planned Aura features or unavailable integrations are implemented.\n"
    )


for _skill_file in sorted(Path(__file__).with_name("skillpacks").glob("*.aura")):
    _skill_id = _skill_file.stem
    if _skill_id not in DOMAIN_SKILLS and _skill_id != "aura-language":
        DOMAIN_SKILLS[_skill_id] = _native_skill_content(_skill_id)


SKILL_PROVIDERS = {
    "codex": ".agents/skills",
    "claude": ".claude/skills",
    "copilot": ".github/skills",
}

AGENT_GUIDE = """# Aura project instructions for AI coding agents

You are working in a project that uses the Aura programming language.

## Before coding
1. Discover the 45 Aura-native skill packs with `aura skill list` and inspect the closest match using `aura skill show SKILL_ID --json`.
2. Read the Aura language reference at https://github.com/ariza0101/aura-language/blob/main/docs/language.md and the formal specification at https://github.com/ariza0101/aura-language/blob/main/docs/language-specification.md
3. Read the project overview at https://github.com/ariza0101/aura-language/blob/main/README.md and specialist skills under .agents/skills, .claude/skills, or .github/skills
4. Check the current runtime and feature status in the Aura repository. Do not assume roadmap items are implemented.
5. Use Aura syntax for .aura programs. Do not silently replace Aura with Python.

## Required engineering loop
- Inspect existing code and tests before changing anything.
- Make one complete, focused change at a time.
- Add regression tests for successful and invalid cases.
- Add or update a runnable .aura example and documentation for user-facing features.
- Run the full test suite and every relevant validation command.
- Fix failures; never skip or weaken tests to obtain a green result.
- Report exactly what ran, what passed, what failed, and what remains unsupported.

## Current reality
Aura is an experimental Python-hosted tree-walking interpreter. It is not a native
compiler, bytecode VM, game engine, Blender replacement, video editor, or AI model
trainer. Integrate external tools only through real, tested APIs and clearly label
mock or unavailable functionality.

## Useful commands
- Discover specialist workflows: aura skill list
- Inspect a skill: aura skill show SKILL_ID --json
- Install from GitHub: python -m pip install "git+https://github.com/ariza0101/aura-language.git"
- Run a program: python -m aura path/to/program.aura
- Check runtime: python -m aura doctor
- Run tests from the cloned repository: python -m pytest -q

When the Aura repository is available, use its root AGENTS.md, aura.json, and
docs/language.md as the authoritative project-specific instructions.
"""

ADAPTERS: dict[str, str] = {
    "agents": "AGENTS.md",
    "agents-skill": ".agents/skills/aura-language/SKILL.md",
    "claude-skill": ".claude/skills/aura-language/SKILL.md",
    "copilot-skill": ".github/skills/aura-language/SKILL.md",
    "claude": "CLAUDE.md",
    "gemini": "GEMINI.md",
    "copilot": ".github/copilot-instructions.md",
    "cursor": ".cursor/rules/aura.mdc",
    "aider": ".aider.conf.yml",
    "roo": ".roo/rules/aura.md",
    "cline": ".clinerules/01-aura.md",
    "windsurf": ".windsurf/rules/aura.md",
    "continue": ".continue/rules/aura.md",
    "llms": "llms.txt",
}
for _provider, _directory in SKILL_PROVIDERS.items():
    for _skill_name in DOMAIN_SKILLS:
        ADAPTERS[f"{_provider}-{_skill_name}"] = f"{_directory}/{_skill_name}/SKILL.md"

ALIASES = {
    "codex": ("agents", "agents-skill", *(f"codex-{name}" for name in DOMAIN_SKILLS)),
    "chatgpt": ("agents", "agents-skill", *(f"codex-{name}" for name in DOMAIN_SKILLS)),
    "claude": ("claude", "claude-skill", *(f"claude-{name}" for name in DOMAIN_SKILLS)),
    "copilot": ("copilot", "copilot-skill", *(f"copilot-{name}" for name in DOMAIN_SKILLS)),
    "github-copilot": ("copilot", "copilot-skill", *(f"copilot-{name}" for name in DOMAIN_SKILLS)),
    "vscode-copilot": ("copilot", "copilot-skill", *(f"copilot-{name}" for name in DOMAIN_SKILLS)),
}



def _content(tool: str) -> str:
    if tool in ("agents-skill", "claude-skill", "copilot-skill"):
        return SKILL_GUIDE
    for provider in SKILL_PROVIDERS:
        prefix = f"{provider}-"
        if tool.startswith(prefix):
            skill_name = tool[len(prefix):]
            if skill_name in DOMAIN_SKILLS:
                return DOMAIN_SKILLS[skill_name]
    if tool == "agents":
        return AGENT_GUIDE
    if tool == "aider":
        return "read:\n  - AGENTS.md\n"
    if tool == "llms":
        return (
            "# Aura\n\n"
            "Aura is an experimental Python-hosted tree-walking programming language.\n"
            "Read AGENTS.md and docs/language.md before writing Aura code.\n"
            "Repository: https://github.com/ariza0101/aura-language\n"
            "Do not claim planned features are implemented. Test every change.\n"
        )
    titles = {
        "claude": "Claude Code", "gemini": "Gemini CLI",
        "copilot": "GitHub Copilot", "cursor": "Cursor",
        "roo": "Roo Code", "cline": "Cline",
        "windsurf": "Windsurf", "continue": "Continue",
    }
    return (
        f"# {titles[tool]}: Aura project rules\n\n"
        "Follow the shared instructions in the repository-root AGENTS.md. "
        "Read README.md, aura.json, and docs/language.md before writing Aura code. "
        "Use implemented Aura syntax only, add tests and examples for changes, "
        "run the full test suite, fix failures, and never claim roadmap features work. Protect secrets: never commit .env, tokens, passwords, cookies, or private user data.\n"
    )


def install(target: Path, requested: list[str], force: bool = False) -> tuple[list[str], list[str]]:
    """Install selected instruction files; return (written, skipped) paths."""
    if not target.exists() or not target.is_dir():
        raise ValueError(f"Target directory does not exist: {target}")

    selected: list[str] = []
    for name in requested:
        if name == "all":
            selected = list(ADAPTERS)
            break
        expanded = ALIASES.get(name, (name,))
        for canonical in expanded:
            if canonical not in ADAPTERS:
                raise ValueError(f"Unknown agent '{name}'. Choose: all, " + ", ".join(ADAPTERS))
            if canonical not in selected:
                selected.append(canonical)

    written: list[str] = []
    skipped: list[str] = []
    for tool in selected:
        relative = Path(ADAPTERS[tool])
        destination = target / relative
        if destination.exists() and not force:
            skipped.append(relative.as_posix())
            continue
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(_content(tool), encoding="utf-8", newline="\n")
        written.append(relative.as_posix())
    return written, skipped


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="aura agent",
        description="Install shared Aura coding instructions into an AI coding-agent workspace.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)
    install_parser = subparsers.add_parser("install", help="write instruction files into a project")
    install_parser.add_argument("directory", nargs="?", default=".", help="target project directory (default: current directory)")
    install_parser.add_argument("--tools", default="all", help="comma-separated tools or 'all' (default: all)")
    install_parser.add_argument("--force", action="store_true", help="replace existing instruction files")
    subparsers.add_parser("list", help="list supported agent instruction formats")
    args = parser.parse_args(argv)

    if args.command == "list":
        for name, path in ADAPTERS.items():
            print(f"{name:24} {path}")
        print("\nProvider aliases:")
        for alias, targets in ALIASES.items():
            print(f"{alias:24} {len(targets)} instruction/skill files")
        return 0

    try:
        names = [part.strip().lower() for part in args.tools.split(",") if part.strip()]
        if not names:
            raise ValueError("Select at least one agent with --tools")
        written, skipped = install(Path(args.directory), names, args.force)
    except (OSError, ValueError) as exc:
        print(f"aura agent: {exc}", file=sys.stderr)
        return 2

    for path in written:
        print(f"Installed: {path}")
    for path in skipped:
        print(f"Kept existing: {path} (use --force to replace)")
    print(f"Aura agent setup complete: {len(written)} written, {len(skipped)} kept.")
    print("This adds project instructions; it does not install AI apps or enable provider permissions.")
    return 0
