# Contributing to AgentFoundry CME

Thanks for your interest in contributing.

## Development setup

```bash
git clone https://github.com/agentfoundry-ai/agentfoundry.git
cd agentfoundry
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -e ".[langchain,openai]"
pip install pytest
```

## Running tests

```bash
pytest tests/ -v
```

## Adding a new finding

1. Add a `check_*` function in `agentfoundry/audit.py` that returns `list[Finding]`.
2. Call it from `audit_path` (or `audit_trace` for runtime checks).
3. Add a test in `tests/test_audit.py` covering the happy path and the negative case.

## Adding a new framework signature

Add the framework name and its import/usage patterns to `FRAMEWORK_SIGNATURES` in `agentfoundry/audit.py`.

## Pull requests

- Keep PRs focused: one finding or one feature per PR.
- All new code must have tests.
- Run `pytest` before opening the PR.

## Reporting issues

Open an issue at https://github.com/agentfoundry-ai/agentfoundry/issues.
Please include the output of `agentfoundry audit <path> --format json`.
