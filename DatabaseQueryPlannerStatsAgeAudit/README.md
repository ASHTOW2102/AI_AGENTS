# DatabaseQueryPlannerStatsAgeAudit

Flags tables whose query planner statistics have not been refreshed within the configured max age, risking the optimizer choosing a poor execution plan based on stale row estimates.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
