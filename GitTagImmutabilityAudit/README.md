# GitTagImmutabilityAudit

Flags git repositories with no tag protection rules, allowing release tags to be deleted or re-pointed after publication.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
