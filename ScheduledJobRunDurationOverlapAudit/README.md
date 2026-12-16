# ScheduledJobRunDurationOverlapAudit

Flags scheduled jobs whose typical run duration exceeds their scheduling interval, risking overlapping concurrent runs.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
