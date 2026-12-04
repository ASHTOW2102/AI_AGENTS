# FeatureFlagOrphanedFlagAudit

Flags feature flags defined in the flag management system with no matching reference found anywhere in the codebase.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
