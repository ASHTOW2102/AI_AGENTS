# OAuthRefreshTokenRotationAudit

Flags OAuth clients using refresh tokens that are not rotated on use, so a single leaked refresh token stays valid for its entire lifetime.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
