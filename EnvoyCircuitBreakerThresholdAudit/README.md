# EnvoyCircuitBreakerThresholdAudit

Flags Envoy proxy clusters without circuit breaker thresholds, risking cascading failure under upstream distress.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
