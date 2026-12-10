# ServerlessConcurrencyThrottleAudit

Flags serverless functions without reserved or provisioned concurrency limits, risking downstream resource exhaustion under burst traffic.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
