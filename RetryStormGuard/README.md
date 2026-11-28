# RetryStormGuard

Flags clients that retry failed requests without jittered backoff, so a transient outage causes every client to hammer the service back online in lockstep.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
