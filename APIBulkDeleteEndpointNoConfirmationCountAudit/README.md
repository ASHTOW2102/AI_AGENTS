# APIBulkDeleteEndpointNoConfirmationCountAudit

Flags bulk-delete API endpoints that accept a broad wildcard-style filter without first returning a preview count of how many rows would be affected, risking a client typo silently deleting far more than intended.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
