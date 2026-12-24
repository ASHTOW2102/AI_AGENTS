# DatabaseSchemaMigrationRollbackUntestedAudit

Flags production database migrations, especially destructive ones, that were applied without ever testing the rollback path first.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
