# SearchQueryCircuitBreakerAudit

Flags search service clients with no circuit breaker configured, letting a degraded search backend cascade failures into the calling service.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
