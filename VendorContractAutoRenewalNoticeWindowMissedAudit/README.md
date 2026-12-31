# VendorContractAutoRenewalNoticeWindowMissedAudit

Flags vendor contracts with an auto-renewal clause whose cancellation notice deadline is approaching with no internal review scheduled, risking an unwanted renewal lock-in.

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
