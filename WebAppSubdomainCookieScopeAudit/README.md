# WebAppSubdomainCookieScopeAudit

Flags session cookies scoped to a parent domain (e.g. .example.com) instead of the specific subdomain, letting any subdomain read and forge the session cookie.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
