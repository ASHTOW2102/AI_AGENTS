# ContainerAddedCapabilityAudit

Flags containers that add Linux capabilities (e.g. SYS_ADMIN, NET_ADMIN) beyond the default set without a documented justification, expanding the kernel attack surface.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
