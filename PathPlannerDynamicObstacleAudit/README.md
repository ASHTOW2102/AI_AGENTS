# PathPlannerDynamicObstacleAudit

Flags path planners that do not replan when a dynamic obstacle appears, instead continuing to execute a path computed against a stale obstacle map.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
