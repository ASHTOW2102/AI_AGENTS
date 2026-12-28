# CustomerSupportCannedResponseOutdatedPricingAudit

Flags support team canned responses that quote pricing or plan details which no longer match the current published pricing page.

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
