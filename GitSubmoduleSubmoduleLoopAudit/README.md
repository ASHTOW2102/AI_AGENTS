# GitSubmoduleSubmoduleLoopAudit

Flags repositories whose submodule dependency graph contains a cycle, causing recursive clone/update operations to hang or fail.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
