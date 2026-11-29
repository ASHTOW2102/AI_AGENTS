# SLAMLoopClosureDriftAudit

Flags SLAM pipelines whose accumulated pose drift exceeds the application's own maximum acceptable drift before a loop closure corrects it.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
