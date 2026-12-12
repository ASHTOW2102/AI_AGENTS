# RateLimitHeaderInconsistencyAudit

Flags API gateways returning rate-limit headers that disagree with actual throttling more than the acceptable count.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
