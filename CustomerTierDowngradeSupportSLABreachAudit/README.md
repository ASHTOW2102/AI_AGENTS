# CustomerTierDowngradeSupportSLABreachAudit

Flags open support tickets still tracked against a higher tier's SLA after the customer was downgraded, inflating SLA breach reports for service no longer owed.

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
