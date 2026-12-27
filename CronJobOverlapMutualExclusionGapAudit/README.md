# CronJobOverlapMutualExclusionGapAudit

Flags cron jobs with no mutual-exclusion lock whose run duration can exceed the schedule interval, risking overlapping concurrent runs.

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
