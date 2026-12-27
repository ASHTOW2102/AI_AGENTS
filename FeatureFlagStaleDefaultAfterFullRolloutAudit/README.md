# FeatureFlagStaleDefaultAfterFullRolloutAudit

Flags fully-rolled-out feature flags whose code fallback default still reverts to the old behavior during a flag-service outage.

## Usage

```python
from agent import audit

findings = audit([...])
```

Each finding is a dict with `severity` (`"high"`, `"medium"`, or `"low"`) and `issue` keys.

## Tests

```bash
python -m unittest discover -s tests
```
