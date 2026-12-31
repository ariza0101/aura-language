---
name: software-quality
description: Review code, design test plans, automate tests, debug regressions, assess security, and prepare reliable releases for Aura and its projects.
---

# Software quality and release engineering

## Test pyramid
- Unit-test deterministic functions and parser/runtime semantics.
- Add property-based tests for parsers, serializers, and data structures.
- Add integration tests for filesystem, network, database, editor, and engine boundaries.
- Add end-to-end tests for user workflows.
- Add performance benchmarks for representative workloads.
- Keep regression tests for every fixed bug.

## Debugging
Reproduce the failure, capture exact versions and logs, reduce to a minimal case, locate the root cause, add a failing test, fix it, and rerun the focused and full suites. Never delete a test merely because it fails.

## Security review
Validate untrusted inputs and paths. Apply least privilege, explicit user approval for destructive actions, secure secret storage, dependency scanning, and clear audit logs. Never execute untrusted plugin code inside the current Aura interpreter and call it sandboxed.

## Release gates
Require passing supported-version CI, package installation smoke tests, docs/examples checks, dependency review, SBOM, licence audit, secret scan, platform build checks, and a rollback plan. For a security-sensitive release, obtain independent review.

## Honest reporting
Separate test execution from static checks. Report exact test counts and environments. If external software, GPU, network service, or platform was not available, mark it untested. Never fabricate performance or compatibility results.
