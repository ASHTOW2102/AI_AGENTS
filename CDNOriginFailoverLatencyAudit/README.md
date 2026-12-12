# CDNOriginFailoverLatencyAudit

Flags CDN origin failover events whose latency exceeds the configured maximum.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
