# WebAppWebSocketOriginValidationAudit

Flags WebSocket servers that accept the upgrade handshake without validating the Origin header, allowing a malicious page to open a cross-site WebSocket connection.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
