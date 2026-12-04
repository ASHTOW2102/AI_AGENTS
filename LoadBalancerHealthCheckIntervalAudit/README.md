# LoadBalancerHealthCheckIntervalAudit

Flags load balancer health checks with an interval too long relative to the configured unhealthy threshold, delaying detection of failed backends.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
