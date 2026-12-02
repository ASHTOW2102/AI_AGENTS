# ServerlessVPCConnectivityAudit

Flags serverless functions that need to reach a VPC-only resource but are not themselves attached to the VPC.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
