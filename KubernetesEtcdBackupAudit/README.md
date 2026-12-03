# KubernetesEtcdBackupAudit

Flags Kubernetes clusters with no etcd backup configured, risking total and unrecoverable loss of all cluster state on an etcd failure.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
