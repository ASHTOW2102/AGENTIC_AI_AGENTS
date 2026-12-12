# AgentRecursionDepthAudit

Flags agent task delegation chains that recurse deeper than the configured safe depth.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
