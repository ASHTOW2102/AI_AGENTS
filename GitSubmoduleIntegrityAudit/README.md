# GitSubmoduleIntegrityAudit

Flags repositories whose submodules track a branch instead of being pinned to a fixed commit SHA, letting the submodule's upstream silently change what gets pulled in.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
