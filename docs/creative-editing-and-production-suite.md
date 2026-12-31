# Aura creative editing and production suite

## Vision

Aura should provide the language, APIs, runtimes, and integrations needed to build professional creative software: video editors, photo editors, audio workstations, animation and motion-graphics tools, 3D applications, compositors, publishing tools, and AI-assisted production workflows.

This is a product and engineering specification. It does not mean the current Aura interpreter already includes these applications or capabilities. Prefer interoperability with established media formats, codecs, and content-creation tools over inventing incompatible replacements.

## 1. Shared creative application foundation

- GPU-accelerated canvas and viewport framework.
- Dockable panels, tabs, workspaces, customisable layouts, command search, keyboard shortcuts, and contextual menus.
- Multi-document and multi-project workflows.
- Timeline, node graph, layer stack, property inspector, asset browser, and history panel components.
- Non-destructive editing architecture with editable operation graphs and reversible changes.
- Undo/redo transactions, checkpoints, autosave, crash recovery, and version history.
- Precision controls, snapping, guides, rulers, grids, markers, scopes, and overlays.
- Colour-managed UI and viewport rendering.
- High-DPI, multi-monitor, touch, pen, mouse, keyboard, and controller support.
- Plugin APIs for tools, effects, panels, importers, exporters, and file formats.
- Scripting and macro automation with permission controls.
- Accessibility, localisation, right-to-left layouts, scalable UI, keyboard navigation, and screen-reader support.
- Project interchange, asset relinking, dependency collection, and portable project archives.
- Background processing, task queues, progress reporting, cancellation, and resumable jobs.

## 2. Professional video editing

- Multitrack timeline with video, audio, title, subtitle, graphics, and adjustment tracks.
- Frame-accurate editing, timecode, markers, snapping, ripple, roll, slip, slide, trim, and split operations.
- Proxy media, optimised playback, caching, pre-rendering, and background conforming.
- Multicam editing, synchronisation, nested sequences, compound clips, and adjustment layers.
- Transitions, speed changes, retiming, optical-flow integration, freeze frames, and stabilisation.
- Keyframe animation, bezier curves, easing, motion paths, and parameter linking.
- Chroma key, masking, tracking, rotoscoping integrations, compositing, and blend modes.
- Titles, lower thirds, captions, subtitles, templates, and motion graphics.
- Audio waveforms, clip gain, fades, automation, and synchronisation.
- Colour correction, grading, scopes, LUT management, HDR workflows, and shot matching.
- Export presets, render queues, batch exports, format validation, and delivery reports.
- Collaboration, review comments, annotations, and approval workflows.

## 3. Photo and image editing

- Layer-based editing, masks, groups, blend modes, adjustment layers, and smart objects or equivalent linked assets.
- Non-destructive exposure, contrast, curves, levels, white balance, hue, saturation, and colour grading.
- Selection, paths, vector shapes, text, gradients, brushes, patterns, and fills.
- Retouching, healing, cloning, perspective correction, transforms, and content-aware workflows.
- RAW development integrations, lens correction, noise reduction, sharpening, and colour profiles.
- HDR, panorama, focus stacking, batch processing, and image sequence workflows.
- Vector and raster interoperability.
- Typography, text layout, kerning, variable fonts, and text-on-path.
- Image comparison, history snapshots, proofing, and export variants.
- Metadata, copyright information, provenance, and asset cataloguing.

## 4. Audio production and editing

- Multitrack audio timeline and non-destructive clip editing.
- Waveform and spectral displays, selection, fades, crossfades, and time stretching.
- Recording, monitoring, input/output routing, and device configuration.
- Mixer with buses, sends, inserts, automation, metering, and snapshots.
- MIDI editing, piano roll, sequencing, and instrument/plugin hosting integrations.
- Effects and processing plugin interoperability.
- EQ, dynamics, noise reduction, restoration, reverb, delay, modulation, and spatial audio.
- Loudness measurement, true-peak metering, phase and spectrum analysis.
- Surround and immersive audio workflows where supported.
- Podcast, dialogue, music, game-audio, and broadcast project templates.
- Export, stems, mastering chains, metadata, and delivery validation.

## 5. Motion graphics and compositing

- Node-based compositing graphs.
- Layer-based motion graphics.
- 2D and 3D transforms, masks, mattes, blend modes, and effects.
- Keyframe curves, expressions, constraints, and procedural animation.
- Particle systems, typography animation, shape layers, and path animation.
- Planar and 3D camera tracking integrations.
- Green-screen keying, cleanup, paint, and rotoscoping integrations.
- Colour management and high-dynamic-range compositing.
- Render passes, deep-compositing interoperability where supported, and render queues.
- Reusable templates, presets, and motion-design systems.

## 6. 3D content creation and CAD

- Scene graph, viewport navigation, selection, transforms, and gizmos.
- Mesh modelling, topology tools, modifiers, procedural geometry, and geometry nodes.
- Sculpting and retopology integrations.
- UV editing, texture painting, baking, and material authoring.
- Node-based materials and shader authoring.
- Rigging, skinning, weight painting, IK, constraints, and retargeting.
- Keyframe animation, nonlinear animation, simulation, and rendering.
- CAD-oriented parametric solids, constraints, assemblies, measurement, and technical drawings.
- Import/export, unit conversion, validation, and interchange with existing DCC/CAD tools.
- Offline and real-time rendering integrations, render farms, and asset pipelines.

## 7. AI-assisted creative production

AI features must be optional, transparent, controllable, and integrated into human-directed workflows.

- Search and organise assets using text and supported visual/audio metadata.
- Transcribe dialogue and create editable captions.
- Suggest rough cuts, selects, scene groupings, and edit points for human review.
- Detect silence, scene changes, duplicate shots, and technical media issues.
- Generate draft titles, descriptions, storyboards, shot lists, and production notes.
- Assist with masking, object selection, rotoscoping, cleanup, and tracking through integrated models.
- Suggest colour-match starting points and audio cleanup settings.
- Create variations of user-authored graphics and layouts.
- Generate metadata, alt text, and searchable project indexes.
- Explain project structure and identify missing media or broken references.
- Automate repetitive edits through auditable scripts and macros.
- Maintain provenance for generated assets and disclose model use where appropriate.
- Preserve originals and use non-destructive operations wherever possible.
- Require user approval before overwriting, deleting, publishing, or sharing work.
- Respect copyright, licensing, privacy, and consent for source media and generated content.

## 8. Media engine and performance

- Hardware-accelerated decode, encode, effects, compositing, and rendering where available.
- CPU/GPU task scheduling and asynchronous processing.
- Proxy and cache systems with explicit memory and disk budgets.
- Efficient image, audio, video, and 3D data structures.
- Colour-managed processing pipelines and precision-aware formats.
- Deterministic render settings and reproducible export metadata.
- Multithreaded processing, SIMD, and GPU compute where measured to help.
- Low-latency preview and graceful quality scaling.
- Robust handling of corrupt, incomplete, variable-frame-rate, and unsupported media.
- Crash-safe background jobs and resumable renders.
- Performance telemetry that is opt-in and privacy-conscious.

## 9. Formats, codecs, and interoperability

- Extensible media-reader and writer architecture.
- Image formats such as PNG, JPEG, TIFF, OpenEXR, and other formats through maintained libraries.
- Audio formats such as WAV, FLAC, MP3, AAC, and other formats subject to codec licensing and platform availability.
- Video containers and codecs through maintained, legally usable libraries and platform encoders.
- Subtitle and caption interchange.
- Colour profiles and LUT formats.
- 3D interchange formats and scene/asset metadata.
- Layered image and editing project interchange where specifications permit.
- Project packaging, media collection, relinking, and integrity checks.
- Clear codec capability matrix per platform; never imply a codec is supported without validation.

## 10. Collaboration and production pipeline

- Shared project metadata and asset manifests.
- File locking or conflict-aware collaborative editing.
- Review links, comments, annotations, approvals, and version comparisons.
- Proxy sharing and media relinking.
- Team roles and project permissions.
- Cloud rendering and storage adapters.
- Render farm scheduling and job monitoring.
- Asset review, naming rules, metadata validation, and delivery checklists.
- Source control integration for scripts, project metadata, and suitable text-based assets.
- Backup, restore, archive, and retention controls.

## 11. Quality and testing

- Golden-file tests for image, audio, and video processing.
- Frame-accurate timeline and synchronisation tests.
- Colour-science reference tests.
- Audio loudness, phase, and signal integrity tests.
- GPU/CPU parity tests where applicable.
- Format compatibility and malformed-file fuzzing.
- UI automation and accessibility tests.
- Project recovery and crash-injection tests.
- Benchmark suites for decode, playback, effects, rendering, and export.
- Real media test corpus with clear rights and licensing.
- Export verification and reproducibility checks.

## 12. Possible Aura creative products

- **Aura Edit:** professional non-linear video editor.
- **Aura Image:** photo, raster, and vector editing environment.
- **Aura Audio:** recording, editing, mixing, and sound design workstation.
- **Aura Motion:** motion graphics and compositing environment.
- **Aura 3D:** modelling, animation, materials, and rendering environment.
- **Aura CAD:** parametric design and technical drawing tools.
- **Aura Studio:** shared extensible desktop shell and development environment.
- **Aura Render:** render queue, GPU/CPU rendering, and distributed render integrations.
- **Aura Media:** codecs, import/export, transcoding, and asset management libraries.

## Definition of done

No product or feature is considered implemented because it appears in this document. Require working code, tests, documentation, sample projects, real-media validation, accessibility review, and reproducible performance measurements.
