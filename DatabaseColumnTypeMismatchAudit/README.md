# DatabaseColumnTypeMismatchAudit

Flags foreign key columns whose data type does not match the referenced primary key's data type, causing implicit casts that silently defeat index usage on joins.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
