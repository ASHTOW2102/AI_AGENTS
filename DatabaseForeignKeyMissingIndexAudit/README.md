# DatabaseForeignKeyMissingIndexAudit

Flags foreign key columns with no supporting index, causing slow joins and full table scans on cascading deletes.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
