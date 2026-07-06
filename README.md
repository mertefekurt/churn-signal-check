# Churn Signal Check

![Churn Signal Check cover](assets/readme-cover.svg)

Check churn risk notes for owner, reason, and follow-up gaps.

## The rule file is the product

- `unknown-reason` (high): churn reason missing. Fix: capture churn driver.
- `missing-owner` (medium): owner missing. Fix: assign CSM or account owner.
- `missing-followup` (low): follow-up missing. Fix: schedule next action.

Everything else in the repo exists to feed records into those checks and render the answer in a way a person can act on.

## Shell session

```bash
git clone https://github.com/mertefekurt/churn-signal-check.git
cd churn-signal-check
python -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
churn-signal-check examples/sample.txt
churn-signal-check examples/sample.txt --json
```

## Repository shape

```text
.github/        CI workflow
examples/       sample inputs
src/            package source
tests/          test coverage
.gitignore      project file
pyproject.toml  package metadata
```
