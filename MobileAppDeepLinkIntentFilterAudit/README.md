# MobileAppDeepLinkIntentFilterAudit

Flags Android intent filters for deep links that omit android:autoVerify, allowing another app to register the same URL pattern and intercept the link.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
