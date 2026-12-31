# InternalWikiStalePlaybookUnverifiedRunbookAudit

Flags incident response runbooks that haven't been verified against the current architecture since a major related change, risking stale instructions followed mid-incident.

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
