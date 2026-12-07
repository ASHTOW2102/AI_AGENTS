# CloudVPCPeeringTransitiveAccessAudit

Flags VPC peering connections that rely on transitive routing through an intermediate VPC, which cloud providers do not support and silently drops traffic.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
