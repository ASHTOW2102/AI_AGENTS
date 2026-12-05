# KubernetesHPAThrashingAudit

Flags Horizontal Pod Autoscalers with no stabilization window configured, causing rapid scale-up/scale-down thrashing in response to transient load spikes.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
