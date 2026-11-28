# BackupRetentionSentry

Flags backups retained longer than the organization's own legal maximum retention period, itself a compliance liability.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
