# Aura Film, Television, and Cinematic Production

## Vision and status

Aura should support the complete lifecycle of film, television, animation, documentary, music-video, and online-video production. The goal is an interoperable production ecosystem, not one giant application: specialist tools should share project data, colour and audio pipelines, asset metadata, review systems, and reliable interchange.

This document is a long-term specification. These products are not implemented merely because they are described here. Build and validate capabilities incrementally, and integrate established standards and specialist libraries where practical.

## 1. Story development and screenwriting

- Screenplay editor with screenplay-aware formatting, scene headings, action, dialogue, parentheticals, transitions, and character cues.
- Fountain and industry screenplay interchange, plus PDF export with page and layout checks.
- Character, location, prop, costume, and story-world bibles linked to scenes.
- Beat sheets, treatments, outlines, episode breakdowns, series bibles, and revision tracking.
- Scene numbering, revision colours, locked pages, production drafts, and change reports.
- Dialogue versioning, script notes, collaboration, comments, and permissions.
- Continuity-aware search across characters, props, locations, dates, and story events.
- Optional writing assistance for brainstorming, consistency checks, and proofreading; preserve author control and provenance.

## 2. Storyboards, previs, and animatics

- 2D storyboard drawing, panels, shot numbering, annotations, arrows, and camera-direction notes.
- Import sketches, photos, reference frames, and design boards into organised sequences.
- Shot lists linked to screenplay scenes, characters, props, and locations.
- Animatic timeline with frame-accurate duration, temporary dialogue, sound effects, music, and transitions.
- Camera blocking, lens and framing notes, rough 3D staging, and previs scene layouts.
- Automatic storyboard contact sheets, shot-list exports, and review PDFs.
- Version comparison and approvals for directors, cinematographers, production designers, and editors.

## 3. Production planning and management

- Script breakdowns for cast, extras, locations, props, wardrobe, makeup, vehicles, stunts, VFX, sound, and special requirements.
- Stripboards, shooting schedules, day-out-of-days, call sheets, and schedule revisions.
- Location scouting records, maps, photographs, access notes, permits, and contact directories.
- Budget categories, estimates, purchase tracking, cost reports, and approval workflows.
- Crew directory, roles, availability, department contacts, and secure distribution lists.
- Equipment reservations, inventory, check-in/check-out, and maintenance records.
- Risk assessments, emergency contacts, accessibility needs, weather contingencies, and safety briefings.
- Production reports, continuity logs, camera reports, sound reports, and daily progress tracking.
- Offline-first mobile-friendly forms with controlled sync and role-based access.

## 4. On-set camera and media workflows

- Camera reports and metadata capture with timecode, reel, scene, take, camera, lens, frame rate, resolution, and recording settings.
- Support for industry-standard camera metadata and established on-set data-management tools through documented integrations.
- Dailies ingest, checksum verification, duplicate detection, verified backups, and media handoff reports.
- Proxy generation, naming rules, folder templates, metadata preservation, and relinking.
- Sync workflows for production audio, timecode, slate metadata, and waveform-assisted review.
- Dailies review with notes, selects, ratings, annotations, and editorial handoff.
- Camera-original protection: never silently overwrite or destructively modify source media.
- Clear media status, verified-copy indicators, storage capacity, and missing-media warnings.

## 5. Virtual production and real-time stages

- Real-time 3D environments, stage layouts, virtual locations, and scene lighting previews.
- Camera tracking and lens metadata integrations where supported by validated hardware and SDKs.
- LED-wall and projection workflows with colour-management and moiré/refresh validation guidance.
- Real-time background rendering, parallax-aware environments, and camera frustum previews.
- Synchronised timecode, genlock integrations, and multi-system status monitoring where hardware supports them.
- Scene versioning, asset streaming, playback control, and take metadata.
- Calibration tools, stage safety zones, operator roles, and fallback procedures.
- Virtual scouting and director/cinematographer collaboration.

## 6. Film editing and editorial

- Professional non-linear editing with bins, source viewers, record viewers, sequences, tracks, trims, multicam, and nested timelines.
- Frame-accurate editing, source timecode, markers, sync maps, match frames, and edit decision list interchange.
- Proxy/original switching, relinking, media consolidation, and archive preparation.
- Select reels, string-outs, assemblies, rough cuts, fine cuts, and locked-picture milestones.
- Dialogue editing, room tone, production sound sync, temp music, and editorial turnovers.
- Collaborative review, frame-accurate comments, comparison versions, and approval history.
- Reliable interchange with established editing, colour, audio, and VFX applications.

## 7. Visual effects and compositing

- Node-based compositing, multi-layer workflows, masks, mattes, keying, tracking, paint, cleanup, and retiming.
- Rotoscoping and planar/3D tracking integrations, with editable shapes and track data.
- Camera solving, matchmoving, lens distortion workflows, and 3D scene handoff.
- CG integration, render passes, AOVs, deep-image workflows where supported, and cryptomatte-style mattes where compatible.
- Particles, fluids, cloth, rigid bodies, destruction, and other simulation integrations.
- Digital environments, set extensions, green-screen workflows, and background replacement.
- Shot versions, handles, frame ranges, colour metadata, and automated VFX turnover packages.
- Review tools for supervisor notes, annotations, wedges, and final-shot approval.

## 8. 3D animation and character production

- Modelling, sculpting integrations, UVs, texture painting, materials, lighting, and rendering.
- Character rigging, skinning, facial rigs, blend shapes, constraints, and inverse kinematics.
- Keyframe, procedural, motion-capture, and nonlinear animation workflows.
- Retargeting, animation layers, graph editing, pose libraries, and reusable rigs.
- Crowd, hair, fur, cloth, and creature workflows through specialised integrations.
- Shot cameras, layout, blocking, scene assembly, render layers, and asset publishing.
- Interchange with common 3D scene, geometry, animation, and material formats.

## 9. Production sound, dialogue, and music

- Production sound reports, channel maps, metadata, and dialogue takes linked to scene and take records.
- Dialogue editing, ADR planning, cue sheets, Foley, ambience, and sound-effects libraries.
- Multitrack recording, editing, mixing, automation, buses, routing, and plugin interoperability.
- Music spotting, cue sheets, tempo maps, stems, and synchronised picture playback.
- Surround and immersive mixes where supported by the monitoring and delivery environment.
- Loudness, true-peak, phase, channel-layout, and delivery-specification checks.
- Versioned mixes, stems, M&E tracks, and dialogue/music/effects separation.

## 10. Colour science and image finishing

- Managed colour pipelines with documented working spaces, display transforms, and input/output transforms.
- Camera-log and RAW workflows, LUT management, HDR and SDR monitoring, and metadata preservation.
- Primary and secondary grading, curves, qualifiers, windows, tracking, and shot matching.
- Waveform, vectorscope, parade, histogram, gamut, and exposure analysis.
- Scene-referred and display-referred workflow documentation, with clear handling of transforms.
- Review on calibrated displays and explicit notes about monitoring limitations.
- Colour decision lists and interchange with established grading systems where supported.

## 11. Titles, graphics, and finishing

- Opening titles, end credits, lower thirds, captions, subtitles, and language variants.
- Typography, motion templates, vector graphics, safe areas, and broadcast/legal text checks.
- Credits databases linked to approved cast and crew records.
- Picture lock, online conform, final VFX replacement, audio layback, and master assembly.
- Frame-rate, aspect-ratio, raster, timecode, channel-layout, caption, and metadata validation.
- QC reports with detected black frames, freezes, flash patterns, clipping, silence, and technical faults.
- Human review remains required for creative judgement and final delivery approval.

## 12. Deliverables, distribution, and archiving

- Configurable delivery profiles for cinema, broadcast, streaming, festivals, social platforms, and internal review.
- Master, mezzanine, proxy, trailer, teaser, promo, and social cutdown workflows.
- DCP creation or integration with validated DCP tooling, including package and playback verification.
- IMF and broadcast package integrations where supported by validated tools and specifications.
- Caption/subtitle packages, audio stems, textless elements, artwork, metadata, and version manifests.
- Automated QC, checksum manifests, delivery receipts, and recipient-specific packaging.
- Long-term archive plans with checksums, redundant copies, format documentation, and restore tests.
- Rights, music cue, release, licence, territory, and usage metadata tracking.

## 13. Collaboration and production security

- Department-specific workspaces and role-based access for production, editorial, VFX, sound, colour, and delivery.
- Secure review links, expiry controls, watermark options, download permissions, and access logs.
- Version history, approvals, change records, conflict-aware collaboration, and audit trails.
- Encryption in transit and at rest through supported storage providers.
- Secret management, least-privilege integrations, and explicit approval for external sharing or publishing.
- Privacy-aware handling of unreleased footage, personal information, contracts, and talent records.

## 14. AI-assisted filmmaking

- Optional script breakdown suggestions, continuity search, metadata extraction, and production-document drafting.
- Speech transcription, speaker labelling suggestions, subtitle drafts, and searchable dialogue.
- Shot classification, scene-change detection, duplicate-take detection, and media-quality flags.
- Human-reviewed selects, rough-cut proposals, storyboards, previs ideas, and edit suggestions.
- Assistance with rotoscoping, tracking, cleanup, denoising, upscaling, and audio restoration through integrated tools.
- Search across footage using user-authorised visual, dialogue, and metadata indexes.
- AI tools must preserve originals, expose what they changed, support undo, and require approval for destructive actions.
- Respect consent, likeness rights, voice rights, copyright, licensing, privacy, and contractual restrictions.
- Label synthetic or materially altered assets where required by the production's policies or applicable rules.
- Never represent generated footage, performances, or documents as authentic captured material.

## 15. Interoperability and standards

- Prefer documented open or widely adopted interchange formats for scripts, timelines, audio, images, 3D, captions, and metadata.
- Integrate with established editing, VFX, colour, sound, camera, storage, and review systems rather than requiring an all-at-once migration.
- Maintain explicit compatibility matrices by application version, operating system, codec, and hardware.
- Preserve timecode, frame rate, colour metadata, channel layout, naming, and source references across round trips.
- Validate every advertised import/export path with real test projects and round-trip tests.

## 16. Quality gates

- Use rights-cleared test footage, sound, images, scripts, and project files.
- Test timecode, sync, frame accuracy, colour transforms, audio integrity, and metadata preservation.
- Test interrupted ingest, storage failure, crash recovery, relinking, and interrupted rendering.
- Run format fuzzing and malformed-media tests against isolated parsers and decoders.
- Benchmark playback, scrubbing, decode, effects, compositing, render, and export on documented hardware.
- Validate deliverables with independent playback and specification checks.
- Test accessibility, localisation, security, permissions, and collaboration workflows.
- A feature is complete only when working code, tests, documentation, sample projects, and validation evidence exist.

## Product family

- **Aura Story:** screenwriting, story development, and production bibles.
- **Aura Board:** storyboards, shot planning, previs, and animatics.
- **Aura Production:** breakdowns, schedules, call sheets, budgets, and production tracking.
- **Aura Dailies:** on-set ingest, verification, proxies, and review.
- **Aura Edit:** editorial and non-linear video editing.
- **Aura VFX:** compositing, tracking, paint, and effects workflows.
- **Aura Stage:** virtual production and real-time stage integrations.
- **Aura Animate:** character animation and cinematic scene workflows.
- **Aura Sound:** dialogue, Foley, music, mixing, and delivery.
- **Aura Colour:** colour grading and finishing.
- **Aura Deliver:** QC, masters, packaging, distribution, and archive.
- **Aura Studio:** shared project hub and extensible creative workspace.