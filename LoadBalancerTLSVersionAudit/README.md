# LoadBalancerTLSVersionAudit

Flags load balancer listeners that still permit deprecated TLS versions (TLS 1.0/1.1) instead of requiring TLS 1.2 or newer.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
