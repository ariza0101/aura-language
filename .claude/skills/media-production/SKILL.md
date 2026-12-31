---
name: media-production
description: Plan and execute video editing, motion graphics, audio, streaming, clipping, colour, compositing, and delivery workflows using CapCut, Premiere, After Effects, DaVinci Resolve, FFmpeg, OBS, and related tools.
---

# Media production workflow

## Choose the correct application
- CapCut: fast social edits, captions, templates, mobile/desktop timelines.
- Premiere Pro: editorial timelines, multicam, audio/video finishing.
- After Effects: motion graphics, compositing, title animation, VFX.
- DaVinci Resolve/Fusion: editing, colour, audio post, compositing.
- Blender: 3D animation and compositing.
- FFmpeg: reproducible transcodes, proxies, trims, muxing, and batch media operations.
- OBS: recording and live production.
- Audacity/DAWs: audio cleanup and sound design.

Aura does not currently edit media itself. Use the actual target app or its documented scripting/CLI interface. Never invent menu items, APIs, plugin access, or export controls.

## Editing brief
Before editing, identify the reference, target platform/aspect ratio, duration, frame rate, resolution, audio requirements, captions, delivery codec, and whether the source must remain untouched.

## Editorial process
1. Watch/listen to the entire source and identify story beats.
2. Build a shot/beat map with source timecodes and purpose.
3. Select footage for pacing, continuity, clarity, and rights.
4. Assemble a rough cut before effects.
5. Design transitions, speed changes, typography, overlays, sound design, and colour as a coherent system.
6. Mix dialogue, music, and effects so speech remains clear and platform-safe.
7. Add accurate captions and check spelling, safe areas, and readability.
8. Export a review version, inspect it end-to-end, then export delivery settings.
9. Preserve project files and source media; never overwrite originals.

## Technical QA
Check black/frozen frames, dropped frames, audio clipping, sync, colour shifts, missing fonts/media, incorrect aspect ratio, caption timing, and codec compatibility. Use FFprobe/MediaInfo to inspect outputs when available.

## Rights and privacy
Use only footage, music, fonts, logos, and templates the user owns or is licensed to use. Do not remove attribution or watermarks to disguise ownership. Do not upload private footage to cloud services without permission. Keep API keys and client files out of project exports.

## Report honestly
List source clips, edits, effects, export settings, and QA performed. If the editing app is unavailable, provide an actionable edit decision list or script; do not claim the video was rendered.
