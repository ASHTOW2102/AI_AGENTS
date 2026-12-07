# KubernetesClusterRoleBindingWildcardAudit

Flags ClusterRoleBindings that grant a role with wildcard verbs/resources to a broad subject like a default service account, giving cluster-wide admin-equivalent access.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
