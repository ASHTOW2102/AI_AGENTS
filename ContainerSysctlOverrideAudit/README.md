# ContainerSysctlOverrideAudit

Flags containers that override kernel sysctl parameters at the pod/container level, letting a single workload change kernel behavior shared by other tenants on the node.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
