# FeatureFlagDependentFlagOrderingAssumptionAudit

Flags dependent feature flags whose code assumes a prerequisite flag is already enabled with no runtime check, risking undefined behavior if enabled alone.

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
