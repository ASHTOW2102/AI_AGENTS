# CloudNetworkACLOrderingAudit

Flags network ACLs where a broad deny rule has a lower rule number than a more specific allow rule intended to override it, causing the allow rule to never be reached.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
