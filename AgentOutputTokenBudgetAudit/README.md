# AgentOutputTokenBudgetAudit

Flags agent responses whose output token count exceeds the configured per-turn budget.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
