# UnindexedCascadeDeleteForeignKeyAudit

Flags foreign key columns with no supporting index, which forces a full table scan on every parent-row delete, update, or cascade check.

## Usage

```python
from agent import audit

findings = audit([...])
```

Each finding is a dict with `severity` (`"high"`, `"medium"`, or `"low"`) and `issue` keys.

## Tests

```bash
python -m unittest discover -s tests
```
