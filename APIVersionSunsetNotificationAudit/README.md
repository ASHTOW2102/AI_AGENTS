# APIVersionSunsetNotificationAudit

Flags sunset API versions that give clients no advance notification, leaving integrators to discover the shutdown only when their calls start failing.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
