# HelmReleaseRollbackHistoryAudit

Flags Helm releases retaining fewer stored revisions than required to support a safe rollback.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
