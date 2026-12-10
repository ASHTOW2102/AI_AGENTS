# GitLFSMissingTrackingAudit

Flags repositories with large binary files committed directly instead of being tracked through Git LFS.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
