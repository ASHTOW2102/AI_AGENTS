# CloudSnapshotRetentionPolicyAudit

Flags cloud storage snapshots with no retention policy configured, risking indefinite storage cost growth or premature loss of recovery points.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
