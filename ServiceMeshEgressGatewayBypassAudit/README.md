# ServiceMeshEgressGatewayBypassAudit

Flags service mesh configurations that permit direct outbound traffic from workloads without routing through the egress gateway, bypassing centralized egress policy enforcement.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
