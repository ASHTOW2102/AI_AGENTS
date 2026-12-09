# VirtualMachineSnapshotSprawlAudit

Flags virtual machines accumulating old snapshots that consume storage and degrade performance.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
