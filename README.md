# AGENTIC_AI_AGENTS

A growing collection of practical, self-contained AI agents auditing agentic AI and multi-agent system behavior, each a standalone `audit()` check with its own tests.

## Agents

| Agent | What it flags | Tested |
| --- | --- | --- |

## Getting started

Each agent lives in its own folder with an `agent.py` exposing an `audit()` function, a `README.md`, and a `tests/` directory. Clone the repo, `cd` into any agent's folder, and run:

```bash
python -m unittest discover -s tests
```
