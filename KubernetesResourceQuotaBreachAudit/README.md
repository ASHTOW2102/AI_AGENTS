# KubernetesResourceQuotaBreachAudit

Flags Kubernetes namespaces whose resource quota usage has exceeded the safe operating threshold.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
