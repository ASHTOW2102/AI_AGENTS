# IAMRoleTrustPolicyWildcardAudit

Flags IAM role trust policies that allow assumption from wildcard principals.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
