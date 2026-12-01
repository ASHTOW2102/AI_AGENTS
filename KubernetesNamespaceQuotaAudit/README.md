# KubernetesNamespaceQuotaAudit

Flags Kubernetes namespaces with no resource quota, letting any workload in the namespace consume unbounded cluster capacity.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
