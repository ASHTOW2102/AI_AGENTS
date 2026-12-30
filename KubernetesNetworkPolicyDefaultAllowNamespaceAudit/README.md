# KubernetesNetworkPolicyDefaultAllowNamespaceAudit

Flags Kubernetes namespaces with no default-deny NetworkPolicy, letting any pod reach any other pod across the cluster unless explicit restrictions are added.

## Usage

```python
from agent import audit

findings = audit([...])
```

Each finding is a dict with `severity` (`"high"`, `"medium"`, or `"low"`) and `issue` keys.

## Tests

```bash
python -m unittest discover -s tests
```
