# FeatureFlagOrphanedTargetingAudit

Flags feature flags whose targeting rules still reference a user segment or cohort that no longer exists.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
