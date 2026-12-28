# APIBatchEndpointPartialFailureStatusCodeAudit

Flags batch API endpoints that return a blanket 200 OK despite partial item failures, which callers can easily miss unless they inspect per-item status.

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
