# RateLimitHeaderLeakWatch

Flags responses whose rate-limit headers expose an internal backend/shard identifier, handing attackers free infrastructure reconnaissance.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
