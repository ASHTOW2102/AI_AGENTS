# LoadBalancerConnectionDrainAudit

Flags load balancers with no connection draining enabled, abruptly cutting off in-flight requests to an instance being deregistered during a deploy.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
