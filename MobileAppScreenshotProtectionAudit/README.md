# MobileAppScreenshotProtectionAudit

Flags mobile app screens that display sensitive data without blocking screenshots or screen recording.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
