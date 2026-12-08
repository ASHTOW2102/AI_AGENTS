# SearchQueryBoostManipulationAudit

Flags search ranking configurations that let a user-supplied boost parameter apply to any field, allowing a crafted query to force irrelevant content to the top of results.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
