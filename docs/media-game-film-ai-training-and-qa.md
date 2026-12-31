# Aura Media Foundry, Game Studio, Film Studio, AI Training, and Verification

## Status and promise

This is an engineering specification and roadmap, not a statement that these products or models are already implemented. Aura must earn every capability through working code, reproducible tests, documented limitations, sample projects, and release gates. Do not claim that Aura can create a complete commercial game or movie until end-to-end workflows have actually been demonstrated.

## 1. Product family

Build an interoperable suite rather than one monolithic application:

- **Aura Create** — shared creative workspace, project browser, asset library, templates, collaboration, and publishing handoff.
- **Aura Game Studio** — complete 2D/3D game creation, editing, scripting, testing, profiling, and packaging.
- **Aura Film Studio** — story development, pre-production, shooting records, editorial, VFX, sound, colour, finishing, and delivery.
- **Aura Animation Studio** — 2D, 3D, stop-motion, character, creature, motion-graphics, and cinematic animation.
- **Aura Edit** — non-linear video editing, multicamera, effects, colour, audio, captions, and delivery.
- **Aura Image** — raster, vector, RAW, compositing, illustration, layout, and image preparation.
- **Aura Audio** — recording, editing, synthesis, mixing, mastering, and spatial audio.
- **Aura Motion** — compositing, motion graphics, tracking, titles, and node-based effects.
- **Aura 3D** — modelling, sculpting, UVs, materials, rigging, animation, simulation, and rendering.
- **Aura Live** — screen/game/camera capture, streaming, multicamera switching, replay, and broadcast.
- **Aura Clips** — transcript-assisted highlights, short-form edits, reframing, captions, and batch exports.
- **Aura Story** — screenplays, series bibles, storyboards, shot lists, animatics, and narrative design.
- **Aura Production** — schedules, call sheets, budgets, crew, locations, continuity, and production reports.
- **Aura Render** — local and distributed render queues, resource scheduling, and render-farm integrations.
- **Aura Hub** — signed extensions, templates, assets, presets, and compatibility metadata.
- **Aura AI Lab** — model experimentation, dataset preparation, training orchestration, evaluation, and deployment.
- **Aura QA** — unified test orchestration, regression tracking, compatibility matrices, and release evidence.

## 2. Aura Game Studio: game types and workflows

### Genres and project templates

Provide starter projects and reusable systems for:

- 2D platformers, metroidvanias, side-scrollers, and precision movement games.
- 3D platformers, action-adventure, exploration, and open-world games.
- Role-playing games: action RPG, turn-based RPG, tactical RPG, party RPG, dungeon crawler, and narrative RPG.
- Strategy: real-time strategy, turn-based strategy, 4X, tactics, tower defence, and management.
- Simulation: city builder, life simulation, farming, business, vehicle, flight, space, and construction.
- Racing: arcade, circuit, rally, kart, time trial, and vehicle simulation.
- Sports: team sports, individual sports, management, and arcade sports.
- Fighting, rhythm, music, puzzle, card, board, trivia, and party games.
- Survival, crafting, sandbox, colony management, and procedural adventure.
- Horror, mystery, stealth, detective, and story-driven experiences.
- Educational, accessibility-first, serious games, training simulations, and interactive exhibits.
- Multiplayer co-op, competitive arenas, asynchronous play, social worlds, and dedicated-server games.
- Browser games, mobile games, desktop games, handheld targets, XR experiences, and cloud-streamed game clients where supported.

Templates must be starting points, not genre-specific hard limits. Provide editable sample levels, source code, assets with clear licences, automated tests, and performance budgets.

### Game editor and creation tools

- Scene hierarchy, inspector, asset browser, viewport, console, timeline, graph editor, and project settings.
- Entity-component systems, scenes, prefabs, reusable components, events, state machines, and data-driven configuration.
- Visual scripting connected to inspectable Aura source; generated code must remain editable and understandable.
- Terrain, level blockout, tilemaps, world partitioning, procedural generation, lighting, materials, shaders, particles, foliage, water, weather, and environment tools.
- Character, vehicle, camera, animation, rigging, inverse kinematics, retargeting, facial animation, and cinematic sequencer.
- UI layout, menus, HUD, accessibility settings, localisation, subtitles, dialogue, quest graphs, inventory, save systems, and progression.
- Physics, collision, navigation, pathfinding, crowds, vehicle dynamics, and simulation integrations.
- Audio scenes, spatial sound, adaptive music, dialogue pipelines, and mix snapshots.
- Asset import, texture/mesh optimisation, LOD, streaming, compression, dependency tracking, and reproducible asset cooking.
- Hot reload where safe, play-in-editor, pause, frame-step, runtime inspection, and remote device preview.

### Game quality and release

- Automated project builds for supported targets and architectures.
- Unit tests, gameplay tests, scene tests, input tests, save/load tests, localisation checks, and accessibility tests.
- Bot-driven playthroughs for bounded test scenarios, with reproducible seeds and traceable failures.
- Performance budgets for frame time, CPU, GPU, memory, loading, storage, network, and battery.
- Crash symbolication, crash reproduction projects, regression bisection, and release candidate reports.
- Multiplayer authority checks, protocol fuzzing, server load tests, reconnect tests, and privacy-preserving telemetry.
- Build signing, dependency manifests, software bill of materials, patch validation, rollback, and platform certification checklists.
- Game balance tools based on transparent, consent-respecting test data; never fabricate player metrics.

## 3. Aura Film Studio: make movies and series from idea to master

### Development and writing

- Feature films, shorts, documentaries, animation, episodic television, web series, trailers, music videos, educational films, and branded productions.
- Screenplay editor with scene headings, action, dialogue, character cues, revisions, pagination, and Fountain interchange.
- Treatments, beat sheets, outlines, series bibles, character/location/prop bibles, continuity records, and version comparison.
- Story structure boards, scene maps, research notes, rights records, and collaborative feedback.
- AI brainstorming and proofreading must be optional, labelled, editable, and never silently replace the writer's work.

### Pre-production

- Script breakdowns for cast, locations, props, wardrobe, makeup, vehicles, sound, VFX, accessibility, and production needs.
- Shot lists, storyboards, lens/framing notes, camera plans, animatics, previs, and schedule boards.
- Budgets, estimates, stripboards, shooting schedules, call sheets, crew lists, equipment checkouts, and location records.
- Risk assessments, permits, emergency plans, weather contingencies, and production safety documentation.
- Approval states, revision history, department permissions, and controlled distribution.

### Production and dailies

- Camera and sound reports, slate metadata, timecode, scene/take records, lens and camera metadata where available.
- On-set media ingest with checksums, verified copies, duplicate detection, backup status, and handoff reports.
- Proxy creation, audio sync, metadata preservation, dailies review, selects, annotations, and media relinking.
- Virtual production and LED-stage integrations only with tested hardware/SDK compatibility and calibration workflows.
- Never overwrite camera originals; preserve source media and record every derivative.

### Post-production

- Professional editorial: bins, source/record viewers, frame-accurate timeline, multicam, trims, nested sequences, markers, and conform.
- VFX: node compositing, keying, tracking, paint, roto integrations, matchmove, CG passes, simulations, shot versions, and review.
- Animation: 2D/3D character, creature, stop-motion, motion capture, retargeting, facial animation, and cinematic layout.
- Sound: dialogue editing, ADR, Foley, ambience, music, effects, mixing, stems, surround/spatial workflows, and loudness checks.
- Colour: colour-managed workflows, camera RAW/log support where validated, grading, scopes, HDR/SDR, shot matching, and mastering.
- Titles, end credits, lower thirds, captions, subtitles, accessibility deliverables, and localisation variants.
- Finishing, QC, masters, trailers, teasers, social cutdowns, archive packages, and delivery receipts.

### Film delivery and interoperability

- Configurable delivery profiles for cinema, broadcast, streaming, festivals, education, and social publishing.
- Validate frame rate, raster, aspect ratio, audio layout, loudness, captions, colour metadata, timecode, and package integrity.
- Interchange with established editing, audio, colour, VFX, and 3D applications through documented supported formats.
- Track music, footage, font, artwork, voice, likeness, location, and distribution rights.
- Archive project files, masters, source manifests, checksums, licences, captions, and restore instructions.

## 4. Aura Animation Studio

- 2D frame-by-frame drawing, onion skinning, timeline exposure sheets, vector animation, rigged characters, and lip sync.
- 3D modelling, sculpting, retopology, UVs, materials, rigging, skinning, animation graphs, and rendering.
- Stop-motion capture integrations, frame review, replacement frames, and sequence management.
- Character and creature libraries, reusable rigs, pose libraries, motion capture cleanup, retargeting, and facial performance.
- Storyboard-to-animatic-to-layout-to-final-shot workflow with shared camera, scene, audio, and timing data.
- Motion graphics, typography animation, title design, procedural animation, and compositing handoff.
- Animation validation for frame gaps, broken rigs, missing assets, foot sliding indicators, sync, and render output.

## 5. Media creation and editing expansion

### Video and image

- Multitrack editing, multicamera, proxy workflows, nested timelines, speed changes, retiming, transitions, keyframes, masks, and adjustment layers.
- Effects library with searchable categories, editable parameters, presets, keyframes, node graphs, and GPU acceleration where supported.
- Colour correction, grading, scopes, LUT management, HDR/SDR handling, and colour-managed export.
- Image layers, masks, selections, vector paths, typography, RAW development, compositing, retouching, batch processing, and print preparation.
- Motion tracking, stabilisation, chroma key, object removal integrations, screen replacement, and visual cleanup.
- Versioned edits, non-destructive history, autosave, recovery, proxies, relinking, and project interchange.

### Audio and music

- Multitrack recording, waveform and spectral editing, MIDI, virtual instruments, synthesis, samplers, notation integrations, and sound design.
- Equalisation, dynamics, compression, limiting, reverberation, delay, modulation, spatial audio, automation, buses, and plugin hosting.
- Podcast workflows with transcript-linked editing, speaker labelling, noise analysis, chapter markers, captions, and publishing.
- Loudness, true peak, phase, clipping, latency, sample-rate, and channel-layout validation.

### Creator and live production

- Screen/game/camera capture, independent audio tracks, recording markers, capture-health indicators, and interrupted-recording recovery.
- Scene switching, overlays, lower thirds, remote guests, captions, replay, multichannel audio, stream health, and local recording.
- Highlight discovery from authorised transcripts, manual markers, and supported game-event integrations.
- Batch clips, aspect-ratio versions, caption styles, language variants, thumbnails, and platform-specific export validation.
- Publishing calendar, metadata drafts, approval workflows, rights tracking, analytics imports with provenance, and archive packaging.
- Integrations must use supported APIs and explicit account permissions; no covert capture or platform-rule bypass.

## 6. Aura AI Lab: training, adaptation, and evaluation

### Model lifecycle

- Support experiments with permitted open-weight models, hosted model APIs, and small models trained from scratch for educational or specialised tasks.
- Dataset registry with source, licence, consent, provenance, version, retention, and permitted-use metadata.
- Data ingestion for text, code, images, audio, video metadata, and structured examples where legally and technically supported.
- Data cleaning, deduplication, quality scoring, sensitive-data filtering, contamination checks, and train/validation/test separation.
- Tokenisation and preprocessing pipelines with reproducible configurations.
- Fine-tuning adapters and parameter-efficient methods where supported by the chosen model/toolchain.
- Training job orchestration with resource estimates, checkpoints, cancellation, experiment tracking, and failure recovery.
- Model registry with versioned weights or adapter references, configuration, evaluation reports, licences, and deployment status.
- Quantisation and inference optimisation only after accuracy and safety regressions are measured.
- Export to supported local or hosted inference runtimes with clear hardware requirements.

### Aura-specialist models and assistants

Develop and evaluate specialist assistants for:
- Aura language syntax, compiler diagnostics, standard library, and project architecture.
- Game design, level review, gameplay QA, and asset metadata.
- Film production planning, screenplay structure checks, continuity search, and shot metadata.
- Video editing assistance, transcript search, clip proposals, caption correction, and media organisation.
- Audio production assistance, transcription, mix diagnostics, and sound-library search.
- 2D/3D asset tagging, scene inspection, animation validation, and render troubleshooting.
- Documentation, testing, release engineering, and developer support.

Do not assume a model must be trained from scratch. First compare prompting, retrieval, tool use, and small fine-tunes against a measured baseline. Use training only when it improves a defined task enough to justify cost, data, maintenance, and risk.

### Training safety and governance

- Train only on data the project has rights and permission to use.
- Respect copyright, licences, privacy, consent, likeness, voice, and dataset terms.
- Keep evaluation data isolated from training data to reduce leakage.
- Record dataset lineage, preprocessing, model base, hyperparameters, checkpoints, and evaluation versions.
- Test memorisation, privacy leakage, prompt injection, unsafe output, bias, and robustness.
- Provide opt-out and deletion workflows for eligible data sources, subject to documented legal and technical limits.
- Never use private user projects as training data without explicit permission.
- Human review and staged rollout are required before model-generated changes can affect projects or users.

## 7. Aura QA: test everything, continuously

### Test pyramid

- Unit tests for language semantics, libraries, math, codecs, data structures, and UI logic.
- Property-based tests for parsers, serializers, compilers, geometry, timelines, and media transformations.
- Fuzzing for source parsers, project files, media containers, network protocols, plugins, and importers.
- Integration tests across compiler, runtime, editor, assets, databases, media engines, and platform APIs.
- End-to-end tests for complete user journeys: create project, edit, save, reopen, export, package, and restore.
- Golden-file tests for image pixels, audio samples, video frames, captions, geometry, and rendered scenes.
- Compatibility tests across supported OS versions, architectures, GPUs, drivers, codecs, and device classes.
- Performance, memory, battery, latency, startup, throughput, and long-duration soak tests.
- Accessibility, localisation, keyboard navigation, screen-reader, high-contrast, and reduced-motion tests.
- Security tests for dependency integrity, sandbox boundaries, permissions, secrets, plugins, cloud APIs, and agent actions.

### Game test lab

- Launch and scene-load tests, input mapping tests, save/load migration, deterministic replay where possible, and crash recovery.
- AI/bot test agents for bounded gameplay scenarios, pathfinding coverage, stuck-state detection, and repeatable test seeds.
- Multiplayer latency, packet loss, reconnect, server authority, load, and protocol compatibility tests.
- Visual regression captures and frame-time budgets for representative scenes.
- Automated reports must include hardware, driver, build, test seed, reproduction steps, logs, and artifacts.

### Film and media test lab

- Known-good media corpus with documented rights and checksums.
- Frame count, timestamp, audio sync, sample rate, channel layout, caption timing, and metadata tests.
- Golden frames and waveform comparisons for effects and render pipelines.
- Colour transform reference tests and HDR/SDR output checks.
- Long recording, long export, interrupted export, relink, proxy/original switching, and project recovery tests.
- Stream stability tests under controlled bandwidth changes and device interruptions.
- Validate outputs by decoding and inspecting the exported file, not merely trusting an export-success message.

### AI evaluation lab

- Fixed task suites with versioned prompts, tools, datasets, and scoring rubrics.
- Held-out test sets and contamination checks.
- Correctness, factuality, tool-use accuracy, latency, cost, robustness, privacy, and safety metrics.
- Human preference review for creative outputs, with clear criteria and reviewer notes.
- Regression comparisons against the previous model and a non-AI baseline.
- Red-team tests for prompt injection, malicious files, data exfiltration attempts, unsafe tool calls, and permission escalation.
- Release gates based on task-specific thresholds; no model is labelled trained, improved, or production-ready without evidence.

## 8. Continuous integration and release automation

- Every pull request runs formatting, linting, type checks where applicable, unit tests, and core integration tests.
- Nightly jobs run larger test matrices, fuzzing campaigns, compatibility checks, and performance benchmarks.
- Release candidates run full end-to-end workflows and produce a signed evidence bundle.
- Test failures are categorised, deduplicated, assigned, and linked to reproducible artifacts.
- Flaky tests are quarantined with owners and deadlines; they are not silently counted as passing.
- Dependency updates run licence, vulnerability, compatibility, and regression checks.
- Build artifacts include provenance, version metadata, checksums, SBOM, and reproducible build information where achievable.
- Rollback and recovery procedures are tested before stable releases.

## 9. Shared architecture and interoperability

- Common project manifest, asset IDs, media graph, metadata schema, and versioned interchange contracts.
- Rational timebase for frame-accurate media timelines and explicit frame-rate conversion.
- Colour, audio, geometry, animation, and coordinate metadata preserved across handoffs.
- Plugin SDK with signed packages, capability permissions, compatibility ranges, sandboxing, and rollback.
- Background job engine with progress, cancellation, retry policy, resource budgets, and recovery.
- Local-first workflows with optional cloud collaboration, storage, compute, and rendering adapters.
- Open formats and documented APIs preferred; proprietary formats supported only through lawful, validated integrations.

## 10. Product experience and learning

- Guided project templates and sample projects for beginners and professionals.
- Interactive tutorials that teach the actual tool and language, not just marketing demonstrations.
- Built-in diagnostics explaining what failed, how to reproduce it, and links to relevant documentation.
- Example gallery with source files, licences, test results, and platform support.
- Accessibility-first defaults, keyboard navigation, screen-reader labels, localisation, and responsive layouts.
- Clear labels for proposal, prototype, alpha, beta, and stable capabilities.
- No fake benchmark numbers, fabricated model scores, or claims that unimplemented modules are available.

## 11. Definition of done

A capability ships only when:
1. Its scope and supported platforms are explicit.
2. Working implementation is merged.
3. Unit, integration, and end-to-end tests pass.
4. Security, privacy, licensing, and accessibility reviews are complete.
5. Documentation and runnable examples match behaviour.
6. Performance and compatibility evidence is recorded.
7. Recovery, rollback, and failure modes are tested.
8. The release label accurately reflects maturity.

## 12. Recommended build order

1. Stabilise Aura Core and its current interpreter; establish continuous integration.
2. Add language conformance tests, diagnostics, collections, modules, formatter, and package foundations.
3. Build the bytecode VM and stable runtime contracts.
4. Deliver Aura QA infrastructure and reproducible build/test reports.
5. Build shared project, asset, media, and plugin foundations.
6. Prototype Aura Edit, Aura Clips, and Aura Capture using established media libraries.
7. Build a small, polished 2D game workflow before expanding to 3D.
8. Build Aura Story and pre-production tools before attempting a complete film pipeline.
9. Add animation, audio, VFX, colour, and rendering through tested integrations.
10. Build Aura AI Lab with data governance and evaluation before any model is described as trained.
11. Expand to advanced 3D, multiplayer, live broadcast, distributed rendering, and cross-platform releases.
12. Pursue native compiler, mobile, XR, embedded, and systems targets as the foundations mature.
