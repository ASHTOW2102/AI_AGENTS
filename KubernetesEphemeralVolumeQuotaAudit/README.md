# KubernetesEphemeralVolumeQuotaAudit

Flags pods using ephemeral storage volumes with no resource quota limit set, letting a single pod fill the node's local disk and evict other workloads.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
