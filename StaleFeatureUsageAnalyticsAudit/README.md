# StaleFeatureUsageAnalyticsAudit

Flags product features still shipped and maintained despite near-zero usage over a sustained measurement window.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
