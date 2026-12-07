# FeatureFlagCrossEnvironmentBleedAudit

Flags feature flags configured in a shared flag management project with no environment key scoping, risking a change meant for staging accidentally applying to production.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
