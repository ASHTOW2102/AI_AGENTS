# LoadBalancerXFFTrustAudit

Flags backends that trust the X-Forwarded-For header for client IP-based decisions (rate limiting, geo-blocking) without the load balancer stripping any client-supplied value first.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
