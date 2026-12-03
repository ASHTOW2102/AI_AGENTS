# CloudNATGatewayFailoverAudit

Flags NAT gateways confined to a single availability zone with no redundant gateway, making that zone's outage take down all outbound connectivity for every AZ routed through it.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
