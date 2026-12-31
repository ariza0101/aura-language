# Aura Live Production, Photography, Simulation, and Immersive Media

## Status and engineering approach

This document expands Aura's creative-software roadmap. These are product specifications and future goals, not implemented capabilities. Build each subsystem as a tested module, use established standards and mature libraries, and clearly report hardware and format limitations.

## 1. Live video production and streaming

- Multi-camera live production with source preview, program output, preview/program switching, and configurable layouts.
- Scene collections, transitions, picture-in-picture, split-screen, lower thirds, scoreboards, clocks, and live graphics.
- Camera capture, capture-card integrations, network video inputs, and source health monitoring where supported.
- Audio mixer with per-source gain, mute, solo, routing, delay, meters, and monitoring.
- Stream encoding profiles, adaptive bitrate integrations, recording, replay buffers, and simultaneous outputs where hardware permits.
- Stream health dashboards for dropped frames, encoder load, bitrate, latency, connection status, and storage.
- Remote guest contribution with permission controls, return audio, sync checks, and connection-quality indicators.
- Live captions, subtitle overlays, multilingual graphics, and accessibility options.
- Live event templates for sports, education, conferences, worship, news, esports, and concerts.
- Instant replay, slow-motion replay, clip marking, and highlight export from recorded sources.
- Virtual sets, chroma key, background replacement, and real-time graphics integrations.
- Recording safety: separate ISO recordings where possible, storage warnings, and clear confirmation of recording state.

## 2. Photography and image workflow

- RAW ingest, camera metadata, lens profiles, white balance, exposure, highlight recovery, and non-destructive development.
- Tethered capture integrations, live preview, camera settings display, and session naming where supported.
- Contact sheets, star ratings, colour labels, flags, collections, and searchable metadata.
- Batch processing, synchronised adjustments, presets, and export recipes.
- Lens correction, perspective correction, panorama stitching, focus stacking, and exposure bracketing integrations.
- Noise reduction, sharpening, demosaicing, chromatic aberration correction, and optical profile management.
- Soft proofing, print profiles, gamut warnings, and calibrated-display workflow notes.
- Face and subject organisation only with user-authorised indexing and privacy controls.
- Duplicate detection, near-duplicate grouping, burst selection, and metadata-based filtering.
- Original preservation, sidecar metadata, version history, and reversible edits.

## 3. Advanced 3D simulation and effects

- Rigid-body, soft-body, cloth, hair, fur, fluid, smoke, fire, and granular simulation integrations.
- Destruction, fracture, debris, particle advection, procedural forces, and collision systems.
- Volumetric rendering, participating media, atmosphere, clouds, fog, and fluid volumes.
- Terrain generation, erosion, rivers, oceans, waves, vegetation scattering, and ecosystem placement.
- Crowd systems, agents, path following, avoidance, and animation variation.
- Vehicle, wheel, suspension, and mechanical simulation integrations.
- Simulation caching, checkpoints, deterministic seeds where possible, and cache validation.
- GPU compute acceleration when supported, with memory budgets and fallback strategies.
- Simulation preview controls, time stepping, substeps, playback, and visual debugging.
- Export of caches and simulation data through documented interchange formats.

## 4. Motion capture and performance capture

- Import and clean motion-capture takes, marker data, skeletons, and timecode.
- Retarget motion to different character rigs with mapping profiles.
- Pose correction, foot contact, root motion, trajectory editing, and motion smoothing.
- Compare takes, blend performances, edit motion layers, and build reusable motion libraries.
- Facial performance capture and blend-shape workflows through supported devices and SDKs.
- Hand and finger tracking integrations where supported.
- Multi-camera capture synchronisation and calibration workflows.
- Camera solve and subject tracking handoff into 3D and compositing.
- Consent, performer permissions, retention controls, and clear labelling of synthetic or altered performances.

## 5. XR, spatial computing, and immersive media

- VR and AR scene authoring, spatial layouts, interactive objects, and user-interface previews.
- Stereo camera rigs, 360-degree video, panoramic image workflows, and spatial audio.
- Headset input, hand tracking, controller interaction, and spatial anchors through platform APIs.
- Real-time performance budgets, frame pacing, comfort settings, and accessibility checks.
- Scene streaming, level-of-detail systems, occlusion, and asset optimisation.
- Virtual galleries, interactive storytelling, product demonstrations, training scenes, and location-based experiences.
- Device capability profiles and explicit compatibility reporting.
- Privacy-conscious handling of spatial maps, camera feeds, and sensor data.

## 6. Graphic design, publishing, and documents

- Page layout with master pages, grids, columns, guides, bleeds, margins, and linked text frames.
- Vector illustration, bezier editing, shape operations, strokes, fills, gradients, and reusable symbols.
- Typography tools for kerning, tracking, variable fonts, OpenType features, and multilingual layout.
- Print-ready PDF export, colour profiles, overprint preview, separations, and preflight checks where supported.
- Brochures, books, magazines, posters, packaging, presentations, social graphics, and brand systems.
- Long-document styles, table of contents, footnotes, cross-references, indexes, and page numbering.
- Data-driven graphics, charts, infographics, diagrams, and reusable templates.
- Asset links, font licensing information, missing-resource reports, and packaging for handoff.
- Accessibility tagging and document structure checks for supported export formats.

## 7. Product visualisation and digital twins

- Parametric product scenes, configurable variants, materials, lighting, and camera presets.
- Turntable animation, exploded views, assembly sequences, and technical callouts.
- CAD-to-render workflows with unit and coordinate validation.
- Interactive product viewers for web and mobile.
- Digital-twin scene data, asset metadata, and links to authorised live data sources.
- Measurement overlays, annotations, and comparison views.
- Batch rendering of product variants and catalogue imagery.
- Accurate material and colour preview workflows with explicit display limitations.

## 8. Colour, camera, and capture management

- Central project colour configuration shared by image, video, compositing, and rendering tools.
- Input transforms, working spaces, display transforms, output transforms, and documented viewing conditions.
- Camera metadata interpretation, lens data, exposure metadata, and timecode preservation.
- Multi-camera synchronisation, frame-rate conversion warnings, and mixed-media timeline diagnostics.
- Display calibration integrations and monitor capability reports where supported.
- HDR preview warnings when the display or operating system cannot show the target range accurately.
- Colour pipeline validation projects and reference image comparisons.

## 9. Review, remote collaboration, and production control

- Browser-based review with frame-accurate comments, annotations, comparison, and approval states.
- Secure review links, access expiry, watermark options, and download controls.
- Live session notes and department-specific review queues.
- Version comparisons for images, video, audio, 3D scenes, and documents.
- Proxy-first collaboration with controlled access to camera originals and high-resolution assets.
- Change notifications, activity history, audit records, and conflict resolution.
- Review exports with timecode, version, reviewer, and decision metadata.

## 10. Accessibility and localisation for creative tools

- Keyboard navigation, remappable shortcuts, screen-reader labels, high-contrast modes, and scalable interface layouts.
- Caption editing, subtitle timing, speaker labels, language variants, and reading-speed checks.
- Right-to-left text layout, bidirectional editing, font fallback, and localisation-aware templates.
- Colour-vision-aware interface indicators that do not rely on colour alone.
- Reduced-motion options, audio descriptions, and accessible review workflows.
- Localised metadata, date/time formats, units, and export profiles.

## 11. Extensibility and creator ecosystem

- Versioned plugin APIs for effects, instruments, renderers, importers, exporters, panels, and workflow automation.
- Sandboxed plugins with explicit filesystem, network, device, and project permissions.
- Plugin signing, provenance, dependency declarations, compatibility ranges, and security review.
- Asset and preset libraries with creator attribution, licensing, versioning, and update history.
- Project templates, node groups, materials, brushes, transitions, sound presets, and production packs.
- Automated compatibility tests and safe rollback for plugin updates.
- Clear separation between official, third-party, experimental, and community content.

## 12. Validation and definition of done

- Use licensed and documented test footage, photographs, sound, 3D assets, fonts, and sample projects.
- Validate capture reliability, audio/video sync, stream continuity, dropped-frame reporting, and recording recovery.
- Test image-processing accuracy, colour transforms, print output, and metadata preservation.
- Test simulation stability, cache integrity, reproducibility, and performance across supported hardware.
- Test XR frame pacing, comfort options, accessibility, and device compatibility.
- Validate document preflight, font handling, PDF structure, and print colour workflows.
- Test plugin isolation, permissions, crash recovery, and compatibility.
- Require working code, tests, documentation, sample projects, compatibility notes, and measured performance before marking any capability complete.

## Product concepts

- **Aura Live:** live switching, streaming, replay, and broadcast graphics.
- **Aura Capture:** camera ingest, tethered photography, and media sessions.
- **Aura Photo:** RAW development, photo cataloguing, and image workflow.
- **Aura Sim:** advanced physical and visual simulation.
- **Aura Mocap:** motion and performance capture workflows.
- **Aura XR:** immersive and spatial experience authoring.
- **Aura Publish:** graphic design, page layout, documents, and print production.
- **Aura Product:** product visualisation and digital-twin workflows.
- **Aura Review:** secure collaborative review and approvals.
- **Aura Hub:** plugins, presets, assets, templates, and creator distribution.
