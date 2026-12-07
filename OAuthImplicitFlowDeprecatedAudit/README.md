# OAuthImplicitFlowDeprecatedAudit

Flags OAuth clients still configured to use the deprecated implicit grant flow, which exposes access tokens in the URL fragment with no client authentication.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
