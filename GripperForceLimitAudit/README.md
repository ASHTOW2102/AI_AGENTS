# GripperForceLimitAudit

Flags grippers commanded to exceed the safe force limit while handling fragile objects, risking crushing the payload.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
