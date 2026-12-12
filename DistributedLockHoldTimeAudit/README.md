# DistributedLockHoldTimeAudit

Flags distributed locks held longer than the safe maximum, risking contention or deadlock-like stalls.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
