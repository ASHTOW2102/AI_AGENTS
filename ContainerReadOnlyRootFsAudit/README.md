# ContainerReadOnlyRootFsAudit

Flags containers running with a writable root filesystem when a read-only root is feasible.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
