# APIThrottleHeaderExposureAudit

Flags API responses exposing more internal throttling headers than the allowed count.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
