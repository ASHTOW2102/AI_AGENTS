# OAuthRedirectUriWildcardAudit

Flags OAuth client registrations using wildcard or overly broad redirect URI patterns.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
