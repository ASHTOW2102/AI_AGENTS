# ServiceMeshSidecarInjectionAudit

Flags mesh-managed namespaces with sidecar injection disabled, silently leaving workloads in that namespace outside the mesh's mTLS and policy enforcement.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
