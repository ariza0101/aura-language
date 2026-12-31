# Blender integration status

## Current status: not implemented

Aura currently has no Blender bridge, Blender add-on, `bpy` bindings, scene importer/exporter, material adapter, animation adapter, or render orchestration API. Blender workflows described elsewhere are roadmap goals, not working Aura features.

## Safe integration path

A real integration should be developed as an optional adapter with:
- A documented minimum Blender version and supported platforms.
- A Blender add-on or Python bridge with a versioned API.
- Explicit project/file permissions and non-destructive defaults.
- Scene, object, collection, mesh, material, camera, light, rig, animation, and render inspection.
- Import/export tests using small redistributable fixture files.
- Headless smoke tests using Blender's background mode where Blender is installed.
- Render output validation for dimensions, file format, colour settings, and successful completion.
- Compatibility tests against each declared Blender release.

## Manual environment probe

After Blender is installed, check that its Python API is available:

```bash
blender --background --python-expr "import bpy; print('Blender', bpy.app.version_string)"
```

This only verifies that Blender starts and exposes `bpy`. It does not test an Aura integration. Aura must not report a Blender integration as passing until the actual adapter is loaded and exercised in Blender.

## VS Code

VS Code can edit Aura's Python interpreter, docs, and project files using the checked-in workspace settings. A dedicated Aura syntax extension, language server, debugger, and Blender-aware project tooling are not implemented yet.
