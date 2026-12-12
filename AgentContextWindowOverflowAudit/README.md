# AgentContextWindowOverflowAudit

Flags agent sessions whose context token usage exceeds the model's context window limit.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
