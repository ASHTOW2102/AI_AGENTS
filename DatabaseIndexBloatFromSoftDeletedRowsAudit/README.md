# DatabaseIndexBloatFromSoftDeletedRowsAudit

Flags database tables with a high ratio of soft-deleted rows whose indexes were not built with a partial filter excluding deleted rows, causing indexes to bloat with dead entries that slow every query.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
