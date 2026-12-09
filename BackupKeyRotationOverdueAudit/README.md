# BackupKeyRotationOverdueAudit

Flags backup systems using encryption keys that have not been rotated within policy limits.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
