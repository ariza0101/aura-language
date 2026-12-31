---
name: ai-tooling
description: Integrate AI coding agents, model APIs, local inference tools, retrieval systems, and evaluation pipelines while protecting credentials and user data.
---

# AI tooling and agent integration

## Separate model, harness, and tools
A model generates responses; an agent harness loads instructions and manages context; tools/connectors perform actions. Aura's skills teach compatible agents but do not install models, grant accounts, or bypass provider permissions.

## Integrations
Use official SDKs and current documentation for each provider. Keep provider-specific code behind small adapters. Define timeouts, retries, rate limits, error mapping, token budgets, and telemetry privacy. Test with mocked responses and opt-in live smoke tests.

## Data and evaluation
Use only data with clear rights and provenance. Remove secrets and personal data. Keep train, validation, and held-out evaluation sets separate. Record model/version, prompt, parameters, and evaluation method. Never claim an agent was trained or benchmarked without actually running that process.

## Secret protection
Never hard-code API keys, access tokens, cookies, or passwords. Use environment variables or the host's secret manager; exclude .env files from version control; redact credentials from logs and test fixtures. If a credential is accidentally committed, revoke/rotate it immediately and remove it from history using the provider's documented process.

## Safety and approvals
Require user confirmation before external writes, deployments, purchases, destructive changes, or publishing. Minimise permissions and external data transfer. Do not send private code or data to an AI provider without authorisation.
