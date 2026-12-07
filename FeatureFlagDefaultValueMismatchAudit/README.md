# FeatureFlagDefaultValueMismatchAudit

Flags feature flags whose client-side fallback default value differs from the flag's configured off-state value, causing inconsistent behavior during a flag-service outage.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
