# KubernetesServiceAccountTokenAutomountAudit

Flags pods that automount the default service account token despite never calling the Kubernetes API, giving a compromised container unnecessary cluster credentials.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
