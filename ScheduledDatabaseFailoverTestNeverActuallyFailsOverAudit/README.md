# ScheduledDatabaseFailoverTestNeverActuallyFailsOverAudit

Flags scheduled database failover drills that only validate configuration and connectivity without ever triggering a real failover event, leaving the team with false confidence that failover works when it has never actually been exercised.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
