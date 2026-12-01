# APIAuthenticationBypassHeaderAudit

Flags APIs that trust an internal auth-bypass header without that header being stripped at the public edge, letting an external client set it directly.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
