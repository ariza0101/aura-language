---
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
