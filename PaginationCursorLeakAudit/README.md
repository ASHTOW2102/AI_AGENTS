# PaginationCursorLeakAudit

Flags paginated API endpoints that expose raw internal IDs or offsets as cursors instead of opaque tokens, leaking implementation details.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
