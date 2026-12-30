# APIClientPaginationCursorExpiryMidIterationAudit

Flags paginated API clients whose iteration cursor can expire before a large result set finishes paging, causing a partial dataset to be silently treated as complete.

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
