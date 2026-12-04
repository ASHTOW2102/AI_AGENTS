# MobileAppBackgroundDataLeakAudit

Flags mobile apps that leave sensitive data visible in the app-switcher snapshot/thumbnail when backgrounded, instead of blurring or masking the view.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
