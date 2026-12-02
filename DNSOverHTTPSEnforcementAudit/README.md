# DNSOverHTTPSEnforcementAudit

Flags networks that allow endpoints to use arbitrary DNS-over-HTTPS resolvers, bypassing network-level DNS filtering and monitoring entirely.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
