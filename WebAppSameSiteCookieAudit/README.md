# WebAppSameSiteCookieAudit

Flags session cookies set with SameSite=None, sending them along with every cross-site request and widening CSRF exposure.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
