# FeatureFlagDormantStateAudit

Flags feature flags that have remained fully rolled out or fully off for an extended period without cleanup.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
