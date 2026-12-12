# WebSocketIdleTimeoutAudit

Flags WebSocket connections left open idle longer than the configured timeout.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
