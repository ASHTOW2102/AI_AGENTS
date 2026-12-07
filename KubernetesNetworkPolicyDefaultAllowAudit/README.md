# KubernetesNetworkPolicyDefaultAllowAudit

Flags Kubernetes namespaces with no default-deny NetworkPolicy, leaving pod-to-pod traffic implicitly allowed across the entire namespace.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
