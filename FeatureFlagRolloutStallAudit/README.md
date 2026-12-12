# FeatureFlagRolloutStallAudit

Flags feature flag rollouts that have stalled at a partial percentage longer than the acceptable period.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
