# GitHookBypassFrequencyAudit

Flags repositories where pre-commit or pre-push hooks were bypassed more than the acceptable count in a week.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
