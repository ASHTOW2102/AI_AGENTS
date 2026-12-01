# MobileAppBiometricFallbackAudit

Flags mobile apps using biometric authentication that fall back to a weak short PIN, since the fallback becomes the real security level an attacker targets.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
