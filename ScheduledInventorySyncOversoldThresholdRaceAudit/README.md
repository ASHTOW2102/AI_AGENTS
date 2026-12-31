# ScheduledInventorySyncOversoldThresholdRaceAudit

Flags inventory sync jobs whose reconciliation schedule is too infrequent relative to checkout velocity, letting concurrent checkouts oversell limited-stock items between sync cycles.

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
