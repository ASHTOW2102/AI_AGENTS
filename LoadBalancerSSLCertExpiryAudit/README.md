# LoadBalancerSSLCertExpiryAudit

Flags load balancer SSL/TLS certificates that are due to expire within the configured warning window.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
