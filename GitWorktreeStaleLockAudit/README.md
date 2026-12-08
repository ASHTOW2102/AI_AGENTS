# GitWorktreeStaleLockAudit

Flags git worktrees with an index.lock file older than the configured staleness threshold, indicating a crashed process left a lock that blocks all further operations.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
