# AgentToolErrorRateAudit

Flags agents whose tool-call error rate exceeds the configured threshold, signaling a broken tool integration.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
