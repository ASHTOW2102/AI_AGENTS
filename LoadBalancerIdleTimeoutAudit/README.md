# LoadBalancerIdleTimeoutAudit

Flags load balancers whose idle timeout is not shorter than the backend's own keep-alive timeout, risking the backend closing a connection the load balancer still considers live.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
