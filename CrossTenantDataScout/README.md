# CrossTenantDataScout

Flags queries against multi-tenant tables that do not filter by tenant ID, risking one tenant reading or modifying another's data.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
