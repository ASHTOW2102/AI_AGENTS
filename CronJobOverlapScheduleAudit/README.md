# CronJobOverlapScheduleAudit

Flags scheduled cron jobs whose expected run durations overlap with the next scheduled invocation.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
