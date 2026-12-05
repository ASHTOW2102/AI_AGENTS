# FeatureFlagTargetingRuleConflictAudit

Flags feature flags with overlapping targeting rules that resolve to contradictory outcomes for the same user segment.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
