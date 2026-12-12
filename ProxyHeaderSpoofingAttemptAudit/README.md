# ProxyHeaderSpoofingAttemptAudit

Flags reverse proxies observing more spoofed forwarding header attempts than the acceptable threshold.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
