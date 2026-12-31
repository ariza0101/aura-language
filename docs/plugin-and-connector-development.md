# Aura plugin and connector development

This guide describes Aura's Aura-only plugin preview and metadata-only connector manifests. Aura can scaffold, validate, and run trusted .aura plugin entry points with the core interpreter. It does not execute Python plugin code, install dependencies, enforce declared permissions as a sandbox, or make connector requests.

## Quick start

Create a plugin manifest:

```bash
python -m aura plugin init ./my-plugin --id org.example.my-plugin --name "My Plugin"
python -m aura plugin validate ./my-plugin/aura-plugin.json
python -m aura plugin run ./my-plugin/aura-plugin.json
```

Create a connector manifest:

```bash
python -m aura connector init ./my-connector --id org.example.my-connector --name "My Connector"
python -m aura connector validate ./my-connector/aura-connector.json
```

The init command refuses to overwrite an existing manifest. Validation is metadata-only: it does not import code, install dependencies, contact a service, or prove runtime compatibility.

## Plugin manifest

A plugin manifest uses `kind: "aura-plugin"` and `schema_version: 1`.

| Field | Meaning |
|---|---|
| `id` | Stable unique ID, lowercase letters/numbers/dots/underscores/hyphens |
| `name` | Human-readable name |
| `version` | Semantic version |
| `api_version` | Aura plugin API version targeted |
| `description` | What the plugin does |
| `permissions` | Explicit requested permission names |
| `capabilities` | Declared feature identifiers |
| `entry_point` | Required safe relative path to an Aura `.aura` source file |
| `dependencies` | Declared dependency identifiers |
| `network_hosts` | Explicit host allowlist; requires network permission |

Example: `examples/plugins/greeter/aura-plugin.json` and its Aura source entry point, `plugin.aura`.

### Aura-only plugin execution

The scaffold command creates `plugin.aura` and a manifest pointing to it. Run it with `aura plugin run path/to/aura-plugin.json`. The current runner uses the normal Aura interpreter and built-ins; it does not load Python modules or grant network, filesystem, process, app-launch, or secret access. Plugin source is trusted code, not a sandbox: Aura module imports can read other Aura source files reachable through relative paths. Do not run untrusted plugins. Permission fields are declarations only until a host permission broker exists.

### Permission vocabulary

The validator currently recognizes:

- `project.read`
- `project.write`
- `network.request`
- `process.spawn`
- `app.launch`
- `secrets.access`

Recognizing a permission name does not grant it. A future runtime must request user approval, enforce the grant at every operation, and default to no permissions.

## Connector manifest

A connector manifest uses `kind: "aura-connector"` and `schema_version: 1`.

| Field | Meaning |
|---|---|
| `provider` | External service or provider identifier |
| `auth.type` | `none`, `host_managed`, `oauth2`, or `api_key` |
| `auth.scopes` | Requested provider scopes |
| `permissions` | Connector runtime permissions |
| `network_hosts` | Exact host allowlist |
| `endpoints` | Declared operations and confirmation requirements |

Example: `examples/connectors/status/aura-connector.json`.

Authenticated connectors must declare `secrets.access`; actual credentials belong in a host-managed secure credential store, never in the manifest or source repository. Non-empty host lists require `network.request`. The validator rejects embedded credential-like fields and unknown permissions.

Read-only GET endpoints can be declared without confirmation. POST, PUT, PATCH, and DELETE endpoints must explicitly set `requires_confirmation: true`. A future runtime must still enforce authorization at call time; a manifest declaration is not enforcement.

## Connector transport options

The future connector SDK should support multiple transports behind one typed interface:

- Local process adapters with a documented protocol.
- HTTPS JSON APIs with strict host allowlists.
- MCP servers where the host agent supports MCP.
- Provider-native connectors supplied by an AI application.
- Local desktop application adapters with explicit user approval.

MCP is an option, not a universal dependency. The host application decides which connector transports it supports.

## Security requirements for a future runtime

A real plugin or connector runtime must not be built by calling Python `exec` on third-party code. Before execution support is released, it needs:

1. Signed or otherwise integrity-verified packages and pinned versions.
2. A permission broker that defaults to deny and asks before granting access.
3. Filesystem roots and network destinations restricted to explicit allowlists.
4. Process launching disabled unless separately approved.
5. Credentials held by the host secure store and never exposed in logs.
6. Timeouts, resource limits, cancellation, and structured error handling.
7. Confirmation for destructive, publishing, billing, account, and data-write actions.
8. Audit records with secret redaction.
9. Disable, revoke, rollback, and uninstall support.
10. Adversarial tests for path traversal, malicious manifests, dependency confusion, prompt injection, and permission escalation.

The current validator provides only metadata checks and is not a sandbox or security certification.

## Compatibility and release testing

Every real adapter should declare:
- Supported Aura API versions.
- Supported external app/provider versions and operating systems.
- Required permissions and optional capabilities.
- A mock-based unit test suite clearly labelled as mocked.
- A real end-to-end smoke test on an installed supported app/service.
- Negative tests for missing credentials, denied permissions, timeouts, rate limits, and unavailable services.
- A migration and deprecation policy.

Do not change a registry entry from planned to implemented until its real adapter tests pass.

## Future package and marketplace layout

A proposed distributable package layout:

```text
my-aura-integration/
  aura-plugin.json
  README.md
  LICENSE
  CHANGELOG.md
  src/
  tests/
  fixtures/
```

A future registry can index signed package metadata, release channels, compatibility, maintainers, dependency provenance, and security advisories. The current Aura registry is a catalogue only; it does not download or install packages.
