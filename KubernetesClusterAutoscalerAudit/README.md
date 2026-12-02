# KubernetesClusterAutoscalerAudit

Flags Kubernetes clusters with no cluster autoscaler enabled, so a node pool at capacity simply fails to schedule new pods instead of growing.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
