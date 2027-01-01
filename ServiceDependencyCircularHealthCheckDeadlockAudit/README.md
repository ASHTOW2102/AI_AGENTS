# ServiceDependencyCircularHealthCheckDeadlockAudit

Flags service health checks that call a peer service's health endpoint as part of determining their own health, which deadlocks both services' health checks together if that peer's check depends back on the original service.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
