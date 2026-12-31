# Aura package manager: local-first foundation

Aura's first package-manager slice supports **local path dependencies**. It is intentionally small and does not pretend to be a public package registry.

## Create a package

```bash
aura package init ./my-library --id org.example.library --name "My Library"
aura package validate ./my-library/aura-package.json
```

Each package has an `aura-package.json` manifest and an Aura `.aura` entry point.

## Add a local dependency

A workspace can reference another package by a relative path inside the workspace:

```json
{
  "schema_version": 1,
  "kind": "aura-package",
  "id": "org.example.app",
  "name": "Example app",
  "version": "0.1.0",
  "entry_point": "main.aura",
  "dependencies": {
    "org.example.library": "vendor/library"
  }
}
```

Dependency paths must be relative and cannot contain parent-directory traversal. The folder at that path must contain a valid package manifest whose ID matches the dependency key.

## Resolve and install

```bash
aura package lock .
aura package install .
```

The lock command writes `aura.lock.json`, recording package IDs, versions, and SHA-256 hashes of manifests. Install copies local dependencies into `.aura/packages/ID/VERSION` and writes the lockfile.

## Important limitations

- Only local path dependencies are supported. There is no remote registry, version-range solver, download, publisher, or package-signature verification yet.
- Installation copies files; it does not execute package code or automatically change Aura's module search path.
- The lockfile records both the manifest hash and a deterministic source-tree SHA-256 digest. Generated `.git`, `.aura`, and `__pycache__` paths are excluded; symlinks are rejected.
- This is not a sandbox. Do not execute untrusted Aura source.
- The installer replaces an existing installed package directory with the same ID and version.

The package manager is a foundation for future registry and dependency work, not a production package ecosystem.
