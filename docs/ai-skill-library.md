# Aura-native AI skill library

Aura ships **45 reusable skill packs authored in Aura source** under `aura/skillpacks/`. They are discoverable through the same CLI and can be used by people or AI agents that can inspect the repository or run Aura.

## Use the skill library

Install Aura:

```bash
python -m pip install "git+https://github.com/ariza0101/aura-language.git"
```

Discover and inspect skills:

```bash
aura skill list
aura skill list --json
aura skill show aura-language
aura skill show compiler-engineering --json
```

An AI agent can read the relevant skill with `aura skill show <skill-id> --json`, then follow its workflow and guardrails. For code changes, it must also read the language specification and inspect the actual implementation.

## Skills

### Aura, AI, and software foundations
- `aura-language` — learn the actual Aura syntax, runtime, semantics, and limitations.
- `ai-agents` — agent workflows, orchestration, and tool use.
- `plugin-development` — Aura plugin and connector development.
- `devtools` — CLIs, editor tooling, build tools, and developer workflows.
- `compiler-engineering` — parsers, compiler stages, intermediate representations, and runtimes.
- `systems-programming` — low-level software, resource lifetimes, and platform interfaces.
- `testing` — test design and regression testing.
- `quality-assurance` — release quality and risk-based verification.
- `security` — secure development and threat-aware reviews.
- `networking` — protocols, resilient clients, and network services.
- `performance-engineering` — profiling and reproducible performance work.
- `technical-writing` — verified documentation, tutorials, and API references.
- `research` — evidence synthesis and source quality.

### Application and platform development
- `web-development` — web application development.
- `frontend-development` — accessible user interfaces and browser applications.
- `backend-development` — server-side applications and services.
- `api-engineering` — API design, validation, and compatibility.
- `database-engineering` — data models, queries, and migrations.
- `cloud-architecture` — cloud architecture and operations.
- `desktop-development` — desktop application workflows.
- `mobile-development` — mobile application workflows.
- `devops` — delivery automation and operations.
- `automation` — task automation and repeatable workflows.
- `accessibility` — inclusive interaction and assistive technology support.
- `localization` — internationalization and multilingual software.
- `product-design` — product discovery, UX flows, and requirements.

### AI, data, learning, and science
- `machine-learning` — ML pipelines and model evaluation.
- `data-science` — analysis, statistics, and visualisation.
- `data-engineering` — reliable data pipelines.
- `scientific-computing` — numerical experiments and reproducible simulation.
- `mathematics` — mathematical reasoning and algorithms.
- `learning` — guided learning, explanation, and practice.

### Games, 3D, and robotics
- `game-development` — game systems and production workflows.
- `roblox` — Roblox Studio and Luau workflows.
- `three-dimensional` — 3D content and production.
- `robotics` — robotics software and simulation.
- `embedded-systems` — firmware and constrained devices.
- `electronics` — electronic design and validation.
- `cad-engineering` — parametric CAD and product engineering.
- `architecture-design` — spatial design and architectural workflows.

### Creative production
- `ui-design` — interface and visual design.
- `video-editing` — video editing and delivery.
- `audio` — audio workflows.
- `streaming` — live production and streaming.
- `creative-writing` — original stories, scripts, and narrative development.

## Provider compatibility

The repository includes project instructions and native skill-directory adapters for supported agent tools. Provider support differs: an agent may need to be pointed at the repository, asked to read `AGENTS.md`, or given access to run the Aura CLI. Install available instruction formats with:

```bash
aura agent list
aura agent install . --tools all
```

The 45 skill packs are portable Aura-authored guidance. They do not automatically install external applications, grant account permissions, provide paid services, or make unimplemented Aura frameworks available. Follow each pack's guardrails and verify tool availability before claiming an action succeeded.

## Contribution rule

A new skill must be a valid `.aura` module returning the documented map fields: `id`, `title`, `summary`, `workflow`, and `guardrails`. Keep workflows actionable, guardrails explicit, and all claims aligned with real tool and language capabilities. Run `aura skill list` and the full test suite before merging.
