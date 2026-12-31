# Security policy

## Project status

Aura is experimental. Its current interpreter executes on top of Python and is **not a security sandbox**. The loop iteration limit does not protect against memory exhaustion, expensive computation, file access through host-exposed capabilities, or other denial-of-service risks. Do not run untrusted Aura programs in a privileged process or on a machine containing sensitive data.

The current core language exposes a small set of built-ins, but this is not a security boundary. Plugin and connector manifest validation does not load code or make external requests.

## Reporting a vulnerability

Please do not publish exploit details, credentials, personal data, or a working proof of concept in a public issue.

Use GitHub's **Report a vulnerability** / private vulnerability reporting feature for this repository if it is enabled. If it is unavailable, contact the repository maintainer privately through GitHub before public disclosure. Include the affected commit, impact, reproduction steps, and a suggested mitigation when safe to do so.

## Supported versions

Only the latest development branch is currently maintained. There are no stable release branches or security-support SLAs yet.

## Security engineering expectations

- Never commit API keys, passwords, tokens, signing keys, or private user data.
- Treat source files, plugins, manifests, packages, and external tool output as untrusted input.
- Validate paths and reject traversal outside a project root.
- Use least-privilege permissions for connectors and external processes.
- Require explicit confirmation for destructive or externally visible actions.
- Pin and review dependencies; publish provenance and an SBOM for releases.
- Add negative tests for malformed input, path traversal, permission failures, and resource exhaustion.
- Do not claim sandboxing until a threat model, isolation boundary, escape testing, and independent security review exist.

## Coordinated disclosure

Please allow maintainers reasonable time to investigate and prepare a fix before disclosing details publicly. We will coordinate a disclosure timeline with the reporter where practical.
