# LoadBalancerHealthCheckFlapAudit

Flags load balancer health checks with thresholds too sensitive, causing backend flapping in and out of rotation.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
