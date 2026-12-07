# LoadBalancerMultiAZDistributionAudit

Flags load balancers whose registered targets are concentrated in a single availability zone, eliminating the redundancy multi-AZ deployment was meant to provide.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
