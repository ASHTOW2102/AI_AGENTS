# CronJobTimezoneDaylightShiftAudit

Flags cron jobs scheduled in a local timezone that observes daylight saving, so the job silently runs an hour early or late twice a year instead of at a fixed UTC offset.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
