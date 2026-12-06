# OAuthTokenAudienceValidationAudit

Flags OAuth resource servers that accept access tokens without validating the \"aud\" claim, allowing a token minted for one service to be replayed against another.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
