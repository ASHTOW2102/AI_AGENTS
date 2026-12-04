# DatabaseIndexFragmentationAudit

Flags database indexes whose fragmentation percentage exceeds the configured rebuild threshold, degrading lookup performance.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
