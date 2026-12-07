# ServiceMeshDestinationRuleConflictAudit

Flags service mesh destination rules that define conflicting traffic policies for the same host, causing the mesh's config resolution order to apply an unintended policy.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
