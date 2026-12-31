"""Validate and smoke-run Aura's coding-agent evaluation corpus.

This is a reproducible language/tooling evaluation set, not model-weight training.
"""
from __future__ import annotations

import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
CORPUS = ROOT / "training" / "agent_tasks.jsonl"


def load_tasks() -> list[dict[str, object]]:
    tasks: list[dict[str, object]] = []
    seen: set[str] = set()
    for line_number, line in enumerate(CORPUS.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        try:
            task = json.loads(line)
        except json.JSONDecodeError as exc:
            raise ValueError(f"Invalid JSON on line {line_number}: {exc}") from exc
        required = {"id", "category", "prompt", "reference_example", "expected_features"}
        if not isinstance(task, dict) or not required <= task.keys():
            raise ValueError(f"Line {line_number} is missing required task fields")
        for field in ("id", "category", "prompt", "reference_example"):
            if not isinstance(task[field], str) or not task[field].strip():
                raise ValueError(f"Line {line_number}: {field} must be a non-empty string")
        if task["id"] in seen:
            raise ValueError(f"Duplicate benchmark task ID: {task['id']}")
        seen.add(task["id"])
        features = task["expected_features"]
        if not isinstance(features, list) or not features or not all(
            isinstance(item, str) and item.strip() for item in features
        ):
            raise ValueError(f"Line {line_number}: expected_features must be a non-empty string array")
        example = (ROOT / task["reference_example"]).resolve()
        if ROOT not in example.parents or not example.is_file() or example.suffix != ".aura":
            raise ValueError(f"Line {line_number}: invalid or missing Aura reference example")
        tasks.append(task)
    if len(tasks) < 15:
        raise ValueError(f"Expected at least 15 evaluation tasks, found {len(tasks)}")
    return tasks


def main() -> int:
    try:
        tasks = load_tasks()
    except (OSError, ValueError) as exc:
        print(f"Agent benchmark validation failed: {exc}", file=sys.stderr)
        return 1
    examples = sorted({str(task["reference_example"]) for task in tasks})
    for example in examples:
        result = subprocess.run(
            [sys.executable, "-m", "aura", example],
            cwd=ROOT,
            text=True,
            capture_output=True,
            check=False,
        )
        if result.returncode:
            print(f"Reference example failed: {example}\n{result.stderr}", file=sys.stderr)
            return 1
    print(f"Agent benchmark: {len(tasks)} tasks, {len(examples)} runnable reference examples; OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
