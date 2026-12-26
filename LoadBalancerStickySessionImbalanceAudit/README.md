# LoadBalancerStickySessionImbalanceAudit

Flags backends holding a disproportionate share of sticky sessions under a load balancer, meaning one instance quietly absorbs much more traffic than its peers.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
