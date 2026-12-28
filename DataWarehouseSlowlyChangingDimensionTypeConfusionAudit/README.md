# DataWarehouseSlowlyChangingDimensionTypeConfusionAudit

Flags dimension tables implemented with Type 1 overwrite semantics when downstream historical reports assume Type 2 versioned history, which silently rewrites past reports.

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
