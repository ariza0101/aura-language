---
name: blender-3d
description: Create and automate Blender 3D scenes, modelling, materials, rigs, animation, geometry nodes, rendering, and asset pipelines using Blender's real Python API.
---

# Blender and 3D production

## Runtime truth
Blender automation uses Blender's Python API (`bpy`) executed by Blender, not the Aura interpreter. Aura currently has no built-in bpy bridge. If Blender is installed, use its background mode or an approved add-on/script workflow; otherwise provide a reproducible Blender Python script and state it was not executed.

## Workflow
1. Inspect the .blend file, Blender version, render engine, units, colour management, and linked assets.
2. Preserve the source file. Work on a copy or save a versioned output.
3. Build reusable collections, named objects, materials, modifiers, rigs, and node groups.
4. Prefer non-destructive modifiers and procedural Geometry Nodes where appropriate.
5. Validate object transforms, mesh normals, UVs, materials, texture paths, rig weights, animation actions, and scene scale.
6. Set render engine, resolution, frame range, samples, denoising, colour management, and output paths explicitly.
7. Run a low-cost preview before a final render. Check missing assets and render logs.
8. Export with explicit formats, axis conventions, scale, applied transforms, and texture packing rules.

## Automation
Use `bpy` APIs documented for the installed Blender version. Make scripts idempotent where practical, check whether objects exist before replacing them, and avoid destructive scene-wide operations. Never overwrite the only source file.

## Asset and privacy hygiene
Track licences and attribution for models, textures, HDRIs, fonts, and add-ons. Do not package assets with unclear rights. Keep credentials and private client files out of scripts and logs.

## Delivery
Include the .blend output or script, Blender version, required add-ons, run command, export settings, and validation performed. Do not claim a render completed unless Blender actually rendered it.
