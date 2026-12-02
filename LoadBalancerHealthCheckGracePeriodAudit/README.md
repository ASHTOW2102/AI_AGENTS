# LoadBalancerHealthCheckGracePeriodAudit

Flags load balancers whose health check grace period is shorter than the application's own startup time, causing healthy-but-still-starting instances to be killed.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
