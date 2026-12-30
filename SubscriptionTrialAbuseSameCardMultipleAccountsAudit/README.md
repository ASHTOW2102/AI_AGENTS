# SubscriptionTrialAbuseSameCardMultipleAccountsAudit

Flags free-trial signups where the same payment card or device fingerprint is reused across many distinct accounts in a short window, consistent with trial abuse.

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
