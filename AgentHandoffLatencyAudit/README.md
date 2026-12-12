# AgentHandoffLatencyAudit

Flags multi-agent handoffs whose latency exceeds the configured maximum, stalling the workflow.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
