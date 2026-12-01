# DatabaseIndexUnusedAudit

Flags database indexes with zero scans over the last 30 days, dead weight that still costs write amplification and storage.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
