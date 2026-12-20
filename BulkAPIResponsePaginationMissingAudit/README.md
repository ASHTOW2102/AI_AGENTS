# BulkAPIResponsePaginationMissingAudit

Flags list-returning API endpoints with no pagination at all, risking unbounded response sizes as the underlying table grows.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
