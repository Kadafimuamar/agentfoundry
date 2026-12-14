# AgentFoundry — Open-source context & memory engine for AI agents

**Own your context. Own your memory. Optimize your cache. Make the model replaceable.**

Stop dumping entire repositories, conversation histories and memory files into your LLM's context window. AgentFoundry helps you inspect, budget and optimize the context your agent actually needs — without replacing your existing framework.

- Intelligent six-tier context assembly (L0–L5)
- Persistent, portable and governed memory
- Prefix-cache optimization and context compaction
- Task-level token and cost observability
- Cloud and local model adapters

## Quickstart

```bash
pip install agentfoundry-cme
agentfoundry audit ./my-agent
agentfoundry optimize ./my-agent --dry-run
```

## Why AgentFoundry?

Your LLM is replaceable. Your agent's accumulated knowledge should not be. AgentFoundry separates portable context, memory and task state from model-specific inference.

## How it works

Agent / framework → Context Management Engine (CME) → model adapter → cloud / local inference. Memory and FinOps attach to the engine. Context Doctor audits existing agents; ContextBench measures cost and quality.

## Integrations

LangChain · OpenAI Agents SDK · Google ADK · Anthropic · CrewAI · Ollama · vLLM · llama.cpp

## Links

- **Website:** https://agentfoundry.me
- **AWE Studio:** https://agentfoundry.me/awe
- **Docs:** https://agentfoundry.me/docs
- **Benchmarks:** https://agentfoundry.me/benchmarks

## License

Apache-2.0 — open-source core. See [LICENSE](LICENSE).
