# DatabaseTableBloatAudit

Flags tables whose dead-row ratio has exceeded the configured bloat threshold, wasting storage and slowing sequential scans.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
