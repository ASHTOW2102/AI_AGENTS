# GitLFSOrphanedObjectAudit

Flags Git LFS objects stored in the remote that no longer have any referencing commit reachable from a branch or tag, wasting storage.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
