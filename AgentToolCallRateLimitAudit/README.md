# AgentToolCallRateLimitAudit

Flags agents issuing tool calls faster than the configured rate limit, risking runaway loops.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
