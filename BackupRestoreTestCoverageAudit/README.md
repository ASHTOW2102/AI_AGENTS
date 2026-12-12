# BackupRestoreTestCoverageAudit

Flags backup systems that have gone too long since the last successful restore test.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
