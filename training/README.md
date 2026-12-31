# Aura agent training and evaluation pack

This directory is a versioned teaching and evaluation corpus for people and AI coding agents working with Aura.

## What it does

- Gives agents consistent prompts across language fundamentals, collections, game logic, media workflows, integrations, debugging, refactoring, documentation, and testing.
- Links each task to a runnable Aura reference example.
- Makes the reference examples executable in CI, so changes to the language can be checked against a stable corpus.
- Provides a foundation for later human-reviewed benchmark scoring and optional fine-tuning dataset conversion.

## Validate and run

From the repository root:

```bash
python scripts/run_agent_benchmark.py
```

The runner validates every JSONL record, checks paths and required fields, then executes each unique reference example with the current Aura interpreter.

## Data format

Each line in `agent_tasks.jsonl` is one independent task with:
- `id`: stable task identifier.
- `category`: evaluation domain.
- `prompt`: task given to an agent.
- `reference_example`: runnable Aura example used as a smoke-test anchor.
- `expected_features`: concepts a human evaluator should check.

## Training versus evaluation

This corpus does **not** train model weights, fine-tune an LLM, or prove that an AI agent solved each prompt. It is an executable teaching/evaluation foundation. Real model training requires a selected model, licensed and reviewed examples, compute, an approved training pipeline, and held-out evaluation data. Do not treat a passing reference-example run as an agent-quality score.

When adding tasks:
1. Keep prompts self-contained and realistic.
2. Add a runnable, minimal reference example.
3. Include expected concepts and edge cases.
4. Keep evaluation examples separate from any future held-out test set.
5. Never put API keys, private data, or copyrighted training dumps in the corpus.
6. Require human review before using generated examples for fine-tuning.
