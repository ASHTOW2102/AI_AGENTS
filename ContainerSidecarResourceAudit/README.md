# ContainerSidecarResourceAudit

Flags sidecar containers with no resource requests set, letting them silently compete with the main container for node resources under the scheduler's radar.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
