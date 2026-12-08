# ContainerInitContainerRetryBackoffAudit

Flags pods whose init containers have no backoff configured between restart attempts, hammering a dependency that is still starting up.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
