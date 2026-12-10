# GitBranchProtectionBypassAudit

Flags repository branches with protection rules that allow force pushes or admin bypass of required reviews.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
