# LoadBalancerListenerCertificateChainAudit

Flags load balancer listeners serving a leaf TLS certificate with no intermediate certificate chain attached, causing validation failures for clients that don't cache the intermediate.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
