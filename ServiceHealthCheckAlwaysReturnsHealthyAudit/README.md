# ServiceHealthCheckAlwaysReturnsHealthyAudit

Flags service health check endpoints that always return healthy regardless of downstream dependency status, especially when the load balancer relies on that endpoint to decide whether to keep routing traffic to the instance.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
