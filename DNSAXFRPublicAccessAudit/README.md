# DNSAXFRPublicAccessAudit

Flags authoritative DNS servers that respond to unauthenticated AXFR zone transfer requests from arbitrary clients, leaking the entire zone's record set.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
