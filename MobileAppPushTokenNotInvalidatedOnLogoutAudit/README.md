# MobileAppPushTokenNotInvalidatedOnLogoutAudit

Flags mobile app push notification tokens that remain registered against a device after the user logs out, especially when the token stays tied to the previous account's identity, risking notifications meant for one account reaching whoever is logged in next.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
