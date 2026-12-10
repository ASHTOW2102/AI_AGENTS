# MultiTenantRowLevelSecurityAudit

Flags multi-tenant database tables without row-level security policies, risking cross-tenant data leakage.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
