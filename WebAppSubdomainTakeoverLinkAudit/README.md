# WebAppSubdomainTakeoverLinkAudit

Flags pages that contain a hyperlink to a deprovisioned subdomain, which an attacker can claim and use to host phishing content under a trusted-looking link.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
