# EnvoyRetryBudgetExhaustionAudit

Flags Envoy clusters whose retry budget usage has exceeded the configured ceiling.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
