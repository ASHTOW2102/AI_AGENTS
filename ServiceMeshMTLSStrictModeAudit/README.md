# ServiceMeshMTLSStrictModeAudit

Flags service mesh namespaces running in permissive mTLS mode instead of strict, allowing unencrypted traffic.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
