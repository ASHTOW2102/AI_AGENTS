# ContainerImageBaseEOLAudit

Flags container images built on a base image whose end-of-life date has already passed, meaning it no longer receives security patches.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
