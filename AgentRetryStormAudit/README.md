# AgentRetryStormAudit

Flags agent tool calls that have retried more times than the configured maximum, signaling a retry storm.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
