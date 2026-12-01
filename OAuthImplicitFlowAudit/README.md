# OAuthImplicitFlowAudit

Flags OAuth clients still using the deprecated implicit flow, which returns access tokens directly in the URL fragment with no way to verify the recipient.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
