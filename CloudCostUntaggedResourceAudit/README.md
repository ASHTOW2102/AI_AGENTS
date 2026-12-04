# CloudCostUntaggedResourceAudit

Flags cloud resources with no cost allocation tags, making spend impossible to attribute to a team or project.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
