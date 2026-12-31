# MobileAppInAppPurchaseReceiptValidationClientSideOnlyAudit

Flags in-app purchase flows that validate the receipt only on-device with no server-side verification, letting a jailbroken or patched client fabricate purchases.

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
