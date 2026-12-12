# AgentConversationTurnLimitAudit

Flags agent conversations that exceed the configured maximum turn count without resolution.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
