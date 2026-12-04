# CloudLoadBalancerIdleTimeoutAudit

Flags load balancer idle timeout settings that are shorter than the backend application's keep-alive timeout, causing premature connection resets.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
