# AgentSubagentSpawnRateAudit

Flags orchestrators spawning more concurrent subagents than the configured maximum, risking resource exhaustion.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
