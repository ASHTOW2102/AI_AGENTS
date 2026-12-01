# CloudResourceTagComplianceAudit

Flags cloud resources missing one or more organization-required tags, breaking cost allocation and ownership tracking.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
