# FeatureFlagTargetingOverlapAudit

Flags feature flags whose targeting rules conflict with each other, leaving it ambiguous which rule actually applies to an overlapping user.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
