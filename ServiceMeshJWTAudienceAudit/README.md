# ServiceMeshJWTAudienceAudit

Flags service mesh JWT validation that does not check the audience claim, letting a token issued for one service be accepted by any other service in the mesh.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
