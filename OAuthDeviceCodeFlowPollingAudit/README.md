# OAuthDeviceCodeFlowPollingAudit

Flags OAuth device authorization flow implementations with no polling interval enforcement, letting a client poll the token endpoint far faster than the issued interval and exhaust rate limits.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
