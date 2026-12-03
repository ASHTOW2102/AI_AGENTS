# FeatureFlagStickyBucketingAudit

Flags percentage-rollout feature flags with no sticky bucketing, letting the same user flip between variants on every session instead of getting a consistent experience.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
