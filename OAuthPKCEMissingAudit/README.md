# OAuthPKCEMissingAudit

Flags OAuth authorization code flows for public clients that omit PKCE, leaving the flow vulnerable to authorization code interception.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
