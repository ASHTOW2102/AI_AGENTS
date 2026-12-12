# RedisClusterSlotMigrationStallAudit

Flags Redis cluster slot migrations that have stalled with more pending slots than expected.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
