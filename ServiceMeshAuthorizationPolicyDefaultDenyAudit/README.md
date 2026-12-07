# ServiceMeshAuthorizationPolicyDefaultDenyAudit

Flags service mesh namespaces with no default-deny authorization policy, implicitly allowing any workload in the mesh to call any other workload.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
