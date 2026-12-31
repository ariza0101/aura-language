---
name: web-app-development
description: Build and maintain websites, APIs, desktop apps, mobile apps, databases, deployment pipelines, and integrations with clear architecture and automated tests.
---

# Application development

## Inspect before choosing a stack
Read the repository's package manifests, framework version, existing conventions, deployment target, and tests. Do not replace the stack without a reason.

## Architecture
Separate UI, domain logic, persistence, API boundaries, and configuration. Validate input at trust boundaries. Define error handling, logging, migrations, authentication, authorisation, and accessibility.

## Frontend
Use semantic HTML, responsive layouts, keyboard navigation, accessible labels, loading/error/empty states, and component-level tests. Avoid shipping secrets in browser bundles.

## Backend and data
Use parameterised queries, schema migrations, explicit transactions, least-privilege service accounts, rate limits, and safe error messages. Never log passwords, tokens, session cookies, or personal data unnecessarily.

## Deployment
Use reproducible builds, pinned dependencies, environment-specific configuration, health checks, rollback plans, and monitoring. Confirm before deploying, deleting data, changing DNS, or incurring charges.

## Aura
Use Aura for code that the current interpreter actually supports. It is not a web framework or production application platform yet; do not invent imports, HTTP libraries, classes, or async syntax.
