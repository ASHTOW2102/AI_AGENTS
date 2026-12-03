# WebAppLogoutInvalidationAudit

Flags logout flows that only clear the client-side cookie without invalidating the session server-side, leaving the same session token usable by anyone who captured it before logout.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
