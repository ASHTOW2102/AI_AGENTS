# KubernetesResourceLimitMissingAudit

Flags production Kubernetes workloads deployed without CPU or memory resource limits, risking node-level OOM eviction storms or noisy-neighbor CPU starvation.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
