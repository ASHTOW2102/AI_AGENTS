# FeatureFlagPercentageRoundingAudit

Flags feature flag rollout percentages split across multiple targeting rules whose sum does not equal 100, causing users to fall through to an unintended default.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
