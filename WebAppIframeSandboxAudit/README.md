# WebAppIframeSandboxAudit

Flags iframes embedding third-party or user-controlled content without a restrictive sandbox attribute, allowing embedded scripts full access to the parent context.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
