# DockerHealthcheckMissingIntervalAudit

Flags Docker container healthchecks configured with an interval too long to catch failures promptly.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
