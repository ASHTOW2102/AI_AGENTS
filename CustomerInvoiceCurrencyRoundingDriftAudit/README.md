# CustomerInvoiceCurrencyRoundingDriftAudit

Flags invoices whose line-item totals drift from the stated total by more than the currency's smallest unit, a source of reconciliation mismatches at scale.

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
