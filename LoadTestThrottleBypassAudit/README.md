# LoadTestThrottleBypassAudit

Flags load test traffic that bypassed rate limiting via a test-only header more than the allowed count.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
