# DatabaseVacuumFreezeAgeAudit

Flags tables whose oldest unfrozen transaction age has exceeded the configured threshold relative to the wraparound limit, risking an emergency autovacuum or outage.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
