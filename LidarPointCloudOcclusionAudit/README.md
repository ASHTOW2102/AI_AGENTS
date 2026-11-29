# LidarPointCloudOcclusionAudit

Flags lidar configurations whose occluded field-of-view percentage exceeds the perception stack's own acceptable blind-spot budget.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
