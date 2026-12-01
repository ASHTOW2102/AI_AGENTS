# DatabaseQueryPlanCacheAudit

Flags databases with query plan caching disabled, forcing a full re-plan of every query execution.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
