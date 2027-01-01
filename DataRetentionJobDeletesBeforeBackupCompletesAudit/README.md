# DataRetentionJobDeletesBeforeBackupCompletesAudit

Flags scheduled data retention deletion jobs that purge expired records before the corresponding backup cycle has confirmed completion, risking permanent data loss if the backup that should have captured those records failed silently.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
