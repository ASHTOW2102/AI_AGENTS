# ScheduledReportDeliverySilentFailureAudit

Flags scheduled report runs that get marked successful even though some or all recipients were never actually notified, hiding a delivery outage behind a green status.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
