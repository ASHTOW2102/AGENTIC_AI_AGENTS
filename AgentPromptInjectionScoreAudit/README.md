# AgentPromptInjectionScoreAudit

Flags agent inputs whose prompt-injection risk score exceeds the configured threshold before tool execution.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
