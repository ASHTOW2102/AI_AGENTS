# RobotNetworkLatencyFailsafeAudit

Flags remotely controlled robots with no failsafe behavior on control-link loss, or whose link latency exceeds the acceptable bound despite having one.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
