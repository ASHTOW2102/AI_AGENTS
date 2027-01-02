# InternalFeatureFlagTargetingRuleOrderDependentAudit

Flags feature flag targeting rule sets whose final outcome depends on the order the rules are evaluated in, when that order can be changed by an editor without any review step calling out the order-dependence, risking a silent behavior change from a reorder that looked cosmetic.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
