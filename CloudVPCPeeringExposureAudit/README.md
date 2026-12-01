# CloudVPCPeeringExposureAudit

Flags VPC peering connections that allow transitive routing to an untrusted peer network, extending network trust further than intended.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
