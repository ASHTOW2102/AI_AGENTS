# DatabaseSchemaMigrationRollbackAudit

Flags destructive database migrations shipped with no rollback script, leaving no safe path back if the migration causes a production incident.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
