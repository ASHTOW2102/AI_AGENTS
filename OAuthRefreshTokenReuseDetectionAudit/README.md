# OAuthRefreshTokenReuseDetectionAudit

Flags OAuth authorization servers issuing rotating refresh tokens with no reuse detection, failing to revoke the token family when an already-used refresh token is replayed.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
