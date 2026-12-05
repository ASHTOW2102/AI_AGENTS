# DatabaseDeadlockRateAudit

Flags databases whose observed deadlock rate per hour exceeds the configured acceptable threshold, indicating contention that needs investigation.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
