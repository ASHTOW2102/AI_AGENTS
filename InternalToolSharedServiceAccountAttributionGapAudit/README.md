# InternalToolSharedServiceAccountAttributionGapAudit

Flags internal tools that perform privileged actions under a shared service account with no per-user attribution, making audits unable to trace who triggered an action.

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
