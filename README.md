# churn-signal-check

> Check churn risk notes for owner, reason, and follow-up gaps.

## Quick start Overview

Check churn risk notes for owner, reason, and follow-up gaps. It solves review drift by turning plain-text plans into deterministic CI-friendly findings.

## Input Contract 31

Accepts churn risk note. The reader supports plain text, JSON, JSONL, and CSV so the
tool can fit into scripts, CI jobs, and review exports.

## CLI Walkthrough 31

```bash
python -m pip install -e ".[dev]"
churn-signal-check examples/sample.txt
churn-signal-check examples/sample.txt --json --fail-on medium
python -m churn_signal_check --help
```

## Rule Surface 31

| Rule | Severity | Meaning |
|---|---:|---|
| `unknown-reason` | high | churn reason missing |
| `missing-owner` | medium | owner missing |
| `missing-followup` | low | follow-up missing |

## Validation Notes 31

```bash
ruff check .
pytest
python -m churn_signal_check --help
```

Example risky input:

```text
account acme reason unknown owner none followup missing
```

Architecture: `cli.py` handles arguments, `core.py` reads and evaluates records, and
`rules.py` keeps the project-specific policy explicit.

License: MIT.
