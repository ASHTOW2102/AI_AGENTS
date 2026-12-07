# DatabaseReplicationSlotLagAudit

Flags logical/physical replication slots whose retained WAL has exceeded the configured size threshold because the consumer has fallen behind, risking disk exhaustion on the primary.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
