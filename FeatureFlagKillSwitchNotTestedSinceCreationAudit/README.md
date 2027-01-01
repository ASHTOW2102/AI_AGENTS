# FeatureFlagKillSwitchNotTestedSinceCreationAudit

Flags feature flag kill switches that have never been toggled off since the flag was created, especially when the flag guards a critical code path, leaving no confidence the kill switch actually works when needed.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
