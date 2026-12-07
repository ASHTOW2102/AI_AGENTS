# LoadBalancerTargetDeregistrationDelayAudit

Flags target groups with a deregistration delay longer than the client's request timeout, causing clients to hit connection errors during deploys as old targets are drained too slowly or too abruptly misaligned with timeouts.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
