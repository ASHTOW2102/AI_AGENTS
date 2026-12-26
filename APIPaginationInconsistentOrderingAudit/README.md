# APIPaginationInconsistentOrderingAudit

Flags paginated endpoints sorting on a non-unique key, which can cause rows to be duplicated or silently skipped across pages, especially when writes happen mid-paging.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
