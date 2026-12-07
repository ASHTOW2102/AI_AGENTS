# MobileAppExportedComponentAudit

Flags Android app components (activities, services, receivers) marked exported with no permission restriction, allowing any other app on the device to invoke them.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
