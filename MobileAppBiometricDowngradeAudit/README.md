# MobileAppBiometricDowngradeAudit

Flags mobile apps whose biometric authentication silently falls back to a weaker method (PIN, no auth) without informing the user that protection has been downgraded.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
