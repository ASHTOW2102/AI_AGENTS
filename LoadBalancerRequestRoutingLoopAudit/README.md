# LoadBalancerRequestRoutingLoopAudit

Flags load balancer routing rules where a rule's forwarding target resolves back to the same load balancer listener, creating an infinite request routing loop.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
