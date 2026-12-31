# ServiceAccountKeyNeverRotatedSinceCreationAudit

Flags cloud service account keys that have never been rotated since creation, representing a long-lived credential whose exposure history can never be fully ruled out.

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
