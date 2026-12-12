# AgentCostPerTaskAudit

Flags agent tasks whose accumulated model and tool cost exceeds the configured per-task budget.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
