# MotionPlannerCollisionMarginAudit

Flags motion plans whose planned clearance to the nearest obstacle is below the minimum margin required for safe execution.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
