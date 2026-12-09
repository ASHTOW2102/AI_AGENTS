# APIGatewayRateLimitBypassAudit

Flags API gateway routes where rate limiting can be bypassed via alternate headers or methods.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
