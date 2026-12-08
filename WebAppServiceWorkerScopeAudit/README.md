# WebAppServiceWorkerScopeAudit

Flags service workers registered with a scope broader than the application path that needs it, letting the worker intercept fetch events for unrelated parts of the origin.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
