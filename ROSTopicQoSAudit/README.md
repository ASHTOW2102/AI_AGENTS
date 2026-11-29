# ROSTopicQoSAudit

Flags safety-critical ROS topics configured with best-effort QoS instead of reliable delivery, letting critical messages silently drop.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
