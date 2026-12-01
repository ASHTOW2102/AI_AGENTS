# WebAppPermissionsPolicyAudit

Flags pages that use sensitive browser APIs like camera, microphone, or geolocation with no Permissions-Policy header restricting their use.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
