# ScheduledBillingRunCurrencyConversionRateStalenessAudit

Flags scheduled billing runs that convert foreign-currency charges using an exchange rate snapshot older than the provider's refresh interval, charging a stale rate.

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
