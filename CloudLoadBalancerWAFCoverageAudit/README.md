# CloudLoadBalancerWAFCoverageAudit

Flags internet-facing load balancers with no WAF attached, leaving them with no layer-7 filtering against common web attacks.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
