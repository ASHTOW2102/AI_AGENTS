# GitHistoryRewriteForcePushAudit

Flags repositories that permit force-pushes to the default branch, allowing published history to be rewritten and prior commits silently erased.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
