# RedisEvictionPolicyMismatchAudit

Flags Redis instances using an eviction policy mismatched with their workload type (cache vs. persistent store).

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
