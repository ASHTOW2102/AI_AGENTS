# ContainerImageLayerCacheAudit

Flags Dockerfiles that copy the full source tree before installing dependencies, busting the layer cache and forcing a full dependency reinstall on every code change.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
