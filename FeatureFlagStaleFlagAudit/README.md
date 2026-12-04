# FeatureFlagStaleFlagAudit

Flags feature flags that have been fully rolled out (100%) for longer than the configured cleanup grace period but still exist in code.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
