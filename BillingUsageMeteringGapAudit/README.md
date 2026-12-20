# BillingUsageMeteringGapAudit

Flags billable API calls that bypass the usage-metering pipeline under certain code paths, causing undercounted customer usage.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
