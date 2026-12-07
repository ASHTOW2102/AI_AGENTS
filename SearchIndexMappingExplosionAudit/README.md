# SearchIndexMappingExplosionAudit

Flags search indexes with dynamic field mapping enabled and no field count cap, risking a mapping explosion from unbounded dynamically-created fields.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
