# APISoftDeleteBypassAudit

Flags API endpoints that allow a hard/permanent delete request to bypass the soft-delete flag, destroying records that should only be marked inactive.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
