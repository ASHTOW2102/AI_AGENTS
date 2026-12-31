# ServiceLevelObjectiveErrorBudgetBurnAlertMissingAudit

Flags services with a defined SLO whose error budget is burning fast with no burn-rate alert configured, so the team only notices after the budget is already exhausted.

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
