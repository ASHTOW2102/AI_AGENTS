# LoadBalancerHealthCheckFalsePositiveAudit

Flags load-balancer health checks that only ping a shallow liveness endpoint instead of a deep check, so a backend with a broken dependency still gets traffic routed to it.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
