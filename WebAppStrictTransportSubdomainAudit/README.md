# WebAppStrictTransportSubdomainAudit

Flags HSTS headers that omit the includeSubDomains directive, leaving subdomains unprotected from downgrade attacks.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
