# AgentToolPermissionScopeAudit

Flags agents granted more tool permission scopes than the configured maximum, widening the blast radius of a compromise.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
