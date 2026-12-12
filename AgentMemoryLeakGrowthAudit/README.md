# AgentMemoryLeakGrowthAudit

Flags long-running agent processes whose memory usage has grown past the configured limit.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
