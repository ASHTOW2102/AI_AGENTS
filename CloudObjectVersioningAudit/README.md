# CloudObjectVersioningAudit

Flags cloud storage buckets holding critical data with object versioning disabled, risking unrecoverable overwrite or deletion.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
