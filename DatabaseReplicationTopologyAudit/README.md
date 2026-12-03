# DatabaseReplicationTopologyAudit

Flags databases that require high availability but have zero configured replicas, meaning the primary is a single point of failure.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
