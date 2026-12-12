# ContainerRestartLoopAudit

Flags containers restarting more frequently than the threshold indicating a crash loop.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
