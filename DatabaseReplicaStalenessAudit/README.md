# DatabaseReplicaStalenessAudit

Flags database read replicas whose replication lag exceeds acceptable staleness for read workloads.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
