# APIRateLimitQuotaResetBoundaryBurstAudit

Flags fixed-window rate limiters that let a client burst up to double its quota by timing requests around the window reset boundary.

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
