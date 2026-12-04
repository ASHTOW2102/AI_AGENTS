# MobileAppScreenshotRedactionAudit

Flags mobile app screens displaying sensitive data (card numbers, SSNs) with no screenshot/screen-recording redaction enabled, leaking data via the OS app switcher or screen capture.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
