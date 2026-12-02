# GitForcePushProtectionAudit

Flags shared feature branches (multiple contributors pushing to the same branch) that still allow force pushes, risking silently discarded commits from a teammate.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
