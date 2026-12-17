# DatabaseMigrationLockWaitAudit

Flags schema migrations that acquire a long-held table lock during peak traffic hours, risking a request pile-up.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
