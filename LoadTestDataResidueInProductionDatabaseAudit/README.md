# LoadTestDataResidueInProductionDatabaseAudit

Flags load tests run against the production database that leave synthetic test records behind, polluting analytics and customer-facing lists with fake data.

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
