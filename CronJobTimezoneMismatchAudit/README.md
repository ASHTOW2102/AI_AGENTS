# CronJobTimezoneMismatchAudit

Flags scheduled jobs whose configured timezone offset drifts from the expected execution timezone.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
