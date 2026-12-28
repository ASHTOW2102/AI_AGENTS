# SubscriptionDowngradeFeatureAccessLingersAudit

Flags subscription downgrades where premium feature access isn't revoked despite the billing tier having already changed, letting customers keep paid features for free.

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
