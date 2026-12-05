# ServiceMeshShadowTrafficAudit

Flags service mesh shadow/mirror traffic configurations that forward requests containing live production data to a non-production shadow destination.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
