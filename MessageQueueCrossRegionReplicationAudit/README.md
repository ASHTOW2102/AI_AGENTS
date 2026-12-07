# MessageQueueCrossRegionReplicationAudit

Flags queues holding data subject to regional residency requirements that have cross-region replication enabled, risking data leaving its approved jurisdiction.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
