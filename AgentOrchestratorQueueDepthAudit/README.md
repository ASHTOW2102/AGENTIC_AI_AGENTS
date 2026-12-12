# AgentOrchestratorQueueDepthAudit

Flags multi-agent orchestrators whose task queue depth exceeds the configured maximum, risking backlog collapse.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
