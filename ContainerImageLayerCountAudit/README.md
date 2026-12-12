# ContainerImageLayerCountAudit

Flags container images with more layers than the recommended maximum, slowing pulls and builds.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
