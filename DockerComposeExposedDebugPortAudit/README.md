# DockerComposeExposedDebugPortAudit

Flags Docker Compose services exposing debugger or profiler ports to the host network in non-dev environments.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
