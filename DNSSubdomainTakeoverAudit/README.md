# DNSSubdomainTakeoverAudit

Flags DNS CNAME records pointing at a deprovisioned or unclaimed third-party service endpoint, allowing an attacker to claim the dangling resource and take over the subdomain.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
