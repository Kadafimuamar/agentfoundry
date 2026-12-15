# AgentFoundry — Open-source context & memory engine for AI agents

[![PyPI version](https://img.shields.io/pypi/v/agentfoundry-cme?color=bdf24a&label=PyPI)](https://pypi.org/project/agentfoundry-cme/)
[![Python](https://img.shields.io/pypi/pyversions/agentfoundry-cme?color=0ea5e9)](https://pypi.org/project/agentfoundry-cme/)
[![License](https://img.shields.io/badge/license-Apache--2.0-8b5cf6)](LICENSE)
[![CI](https://github.com/agentfoundry-ai/agentfoundry/actions/workflows/ci.yml/badge.svg)](https://github.com/agentfoundry-ai/agentfoundry/actions)

**Own your context. Own your memory. Optimize your cache. Make the model replaceable.**

Stop dumping entire repositories, conversation histories and memory files into your LLM's context window. AgentFoundry helps you inspect, budget and optimize the context your agent actually needs — without replacing your existing framework.

```bash
pip install agentfoundry-cme
agentfoundry audit agent.py          # audit a specific file
agentfoundry audit .                 # scan current directory
agentfoundry audit . --trace run.jsonl  # from a runtime trace
```

## Why

LLM API costs scale linearly with tokens. Most agent frameworks pass unbounded history, oversized system prompts, and all tool schemas on every call. CME makes the waste visible and actionable.

## Quickstart

```bash
# Install
pip install agentfoundry-cme

# Audit a file or directory
agentfoundry audit agent.py
agentfoundry audit ./my-project/

# Audit a runtime trace (JSONL)
agentfoundry audit . --trace ./run.jsonl

# Propose optimizations (dry-run, no writes)
agentfoundry optimize agent.py --dry-run

# JSON output for CI
agentfoundry audit agent.py --format json | jq '.findings[].severity'
```

## Commands

| Command | What it does |
|---|---|
| `agentfoundry audit <path>` | Static analysis: system prompt size, unbounded history, tool count, caching anti-patterns |
| `agentfoundry audit <path> --trace <file.jsonl>` | Runtime trace analysis |
| `agentfoundry optimize <path> --dry-run` | Shows proposed changes with estimated token savings |
| `agentfoundry benchmark` | ContextBench benchmark runner (v0.2) |

## What CME detects

- **Oversized system prompts** — prompts over 2,000 tokens flagged; over 4,000 flagged as high severity
- **Dynamic timestamps in system prompts** — invalidates KV cache on every call
- **Unbounded message history** — `messages = self.history` without a cap
- **High tool count** — more than 15 tool schemas loaded every call
- **Missing CME instrumentation** — no context budget or FinOps tracking

## Supported frameworks

Auto-detected: LangChain, OpenAI Agents SDK, Google ADK, Anthropic SDK, CrewAI, LlamaIndex.

## Installation

```bash
# Base (audit + optimize)
pip install agentfoundry-cme

# With LangChain integration
pip install "agentfoundry-cme[langchain]"

# With OpenAI Agents SDK
pip install "agentfoundry-cme[openai]"

# With Google ADK
pip install "agentfoundry-cme[adk]"
```

Requires Python 3.9+. No native dependencies — works anywhere Python runs.

## CI integration

```yaml
# .github/workflows/audit.yml
- name: AgentFoundry CME audit
  run: |
    pip install agentfoundry-cme
    agentfoundry audit . --format json > audit.json
    # Fail on high-severity findings
    python -c "
    import json, sys
    r = json.load(open('audit.json'))
    highs = [f for f in r['findings'] if f['severity'] == 'high']
    if highs:
        print(f'FAIL: {len(highs)} high-severity findings')
        sys.exit(1)
    "
```

## Links

- Homepage: https://agentfoundry.me
- Docs: https://agentfoundry.me/docs
- Studio (visual context editor): https://agentfoundry.me/awe
- Benchmarks: https://agentfoundry.me/benchmarks
- Issues: https://github.com/agentfoundry-ai/agentfoundry/issues

## License

Apache 2.0. See [LICENSE](LICENSE).
