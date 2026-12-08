# ContainerDistrolessBaseImageAudit

Flags production container images built on a full OS base image with a shell and package manager, instead of a distroless or minimal base that reduces the attack surface.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
