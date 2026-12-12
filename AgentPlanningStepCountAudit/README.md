# AgentPlanningStepCountAudit

Flags agent planning loops that generate more steps than the configured maximum, risking runaway planning.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
