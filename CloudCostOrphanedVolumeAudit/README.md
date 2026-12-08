# CloudCostOrphanedVolumeAudit

Flags block storage volumes that remain provisioned and billed after their attached instance was terminated, with no deletion-on-termination policy applied.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
