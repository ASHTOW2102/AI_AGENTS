# SessionTimeoutSentry

Flags sessions with no idle timeout configured, so a session left logged in on a shared or stolen device stays valid forever.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
