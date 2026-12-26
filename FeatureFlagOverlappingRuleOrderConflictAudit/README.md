# FeatureFlagOverlappingRuleOrderConflictAudit

Flags feature flags with overlapping targeting rules that disagree on the value to return, so the actual outcome for a user depends on undocumented rule evaluation order.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
