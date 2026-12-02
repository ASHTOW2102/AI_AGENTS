# FeatureFlagEnvironmentLeakAudit

Flags feature flags intended for a non-production environment that are nonetheless enabled in production.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
