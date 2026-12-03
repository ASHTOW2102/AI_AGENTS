# ContainerHostNamespaceAudit

Flags containers sharing the host's PID or network namespace, which lets them see and interact with host processes and network interfaces directly.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
