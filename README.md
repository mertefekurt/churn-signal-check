# Churn Signal Check

| Detail | Value |
| --- | --- |
| Area | operations |
| Entry | `churn-signal-check` |
| Input | plain text |
| Output | terminal findings, optional JSON |

## What gets flagged

- `unknown-reason` - churn reason missing (high); capture churn driver.
- `missing-owner` - owner missing (medium); assign CSM or account owner.
- `missing-followup` - follow-up missing (low); schedule next action.

![Churn Signal Check cover](assets/readme-cover.svg)

## Finding map

![Workflow diagram](assets/readme-diagram.svg)

## Try the fixture

```bash
git clone https://github.com/mertefekurt/churn-signal-check.git
cd churn-signal-check
python -m pip install -e ".[dev]"
churn-signal-check examples/sample.txt
```
