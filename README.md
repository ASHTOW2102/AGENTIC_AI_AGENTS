# AGENTIC_AI_AGENTS

A growing collection of practical, self-contained AI agents auditing agentic AI and multi-agent system behavior, each a standalone `audit()` check with its own tests.

## Agents

| Agent | What it flags | Tested |
| --- | --- | --- |
| [AgentConversationTurnLimitAudit](AgentConversationTurnLimitAudit/) | Flags agent conversations that exceed the configured maximum turn count without resolution | Yes |
| [AgentToolPermissionScopeAudit](AgentToolPermissionScopeAudit/) | Flags agents granted more tool permission scopes than the configured maximum, widening the blast radius of a compromise | Yes |
| [AgentOutputTokenBudgetAudit](AgentOutputTokenBudgetAudit/) | Flags agent responses whose output token count exceeds the configured per-turn budget | Yes |
| [AgentPromptInjectionScoreAudit](AgentPromptInjectionScoreAudit/) | Flags agent inputs whose prompt-injection risk score exceeds the configured threshold before tool execution | Yes |
| [AgentSubagentSpawnRateAudit](AgentSubagentSpawnRateAudit/) | Flags orchestrators spawning more concurrent subagents than the configured maximum, risking resource exhaustion | Yes |
| [AgentOrchestratorQueueDepthAudit](AgentOrchestratorQueueDepthAudit/) | Flags multi-agent orchestrators whose task queue depth exceeds the configured maximum, risking backlog collapse | Yes |
| [AgentToolErrorRateAudit](AgentToolErrorRateAudit/) | Flags agents whose tool-call error rate exceeds the configured threshold, signaling a broken tool integration | Yes |
| [AgentPlanningStepCountAudit](AgentPlanningStepCountAudit/) | Flags agent planning loops that generate more steps than the configured maximum, risking runaway planning | Yes |
| [AgentCostPerTaskAudit](AgentCostPerTaskAudit/) | Flags agent tasks whose accumulated model and tool cost exceeds the configured per-task budget | Yes |
| [AgentRetryStormAudit](AgentRetryStormAudit/) | Flags agent tool calls that have retried more times than the configured maximum, signaling a retry storm | Yes |
| [AgentHandoffLatencyAudit](AgentHandoffLatencyAudit/) | Flags multi-agent handoffs whose latency exceeds the configured maximum, stalling the workflow | Yes |
| [AgentMemoryLeakGrowthAudit](AgentMemoryLeakGrowthAudit/) | Flags long-running agent processes whose memory usage has grown past the configured limit | Yes |
| [AgentRecursionDepthAudit](AgentRecursionDepthAudit/) | Flags agent task delegation chains that recurse deeper than the configured safe depth | Yes |
| [AgentContextWindowOverflowAudit](AgentContextWindowOverflowAudit/) | Flags agent sessions whose context token usage exceeds the model's context window limit | Yes |
| [AgentToolCallRateLimitAudit](AgentToolCallRateLimitAudit/) | Flags agents issuing tool calls faster than the configured rate limit, risking runaway loops | Yes |

## Getting started

Each agent lives in its own folder with an `agent.py` exposing an `audit()` function, a `README.md`, and a `tests/` directory. Clone the repo, `cd` into any agent's folder, and run:

```bash
python -m unittest discover -s tests
```
