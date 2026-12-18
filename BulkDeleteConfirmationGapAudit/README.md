# BulkDeleteConfirmationGapAudit

Flags bulk-delete operations exposed in an admin UI or API that lack a confirmation step or dry-run preview.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
