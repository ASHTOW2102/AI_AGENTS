# FeatureFlagMultiArmedRolloutAudit

Flags multi-variant (A/B/n) flag rollouts with no statistical significance threshold configured, risking a premature winner call on noisy early data.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
