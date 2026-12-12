# GitSubmoduleStalePinAudit

Flags git submodules pinned to a commit far behind the upstream default branch.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
