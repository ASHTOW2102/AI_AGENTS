# ContainerNetworkPolicyDefaultDenyAudit

Flags Kubernetes namespaces with no default-deny network policy, leaving every pod able to reach every other pod by default.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
