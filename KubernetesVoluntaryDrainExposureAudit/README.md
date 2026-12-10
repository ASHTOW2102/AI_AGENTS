# KubernetesVoluntaryDrainExposureAudit

Flags Kubernetes deployments without a PodDisruptionBudget, risking full outage during voluntary node drains.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
