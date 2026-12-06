# ServiceMeshJWTIssuerAudit

Flags service mesh JWT authentication policies that accept tokens from an issuer not on the configured trusted-issuer allowlist.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
