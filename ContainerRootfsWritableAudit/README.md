# ContainerRootfsWritableAudit

Flags containers running with a writable root filesystem, letting a compromised process tamper with binaries or persist malware inside the container.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
