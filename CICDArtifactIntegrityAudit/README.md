# CICDArtifactIntegrityAudit

Flags CI/CD pipelines that deploy build artifacts without verifying a checksum or signature produced at build time.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
