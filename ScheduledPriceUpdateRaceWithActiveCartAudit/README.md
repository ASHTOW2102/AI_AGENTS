# ScheduledPriceUpdateRaceWithActiveCartAudit

Flags scheduled price updates that don't reconcile carts already holding the old price, letting a customer check out at a price that no longer exists.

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
