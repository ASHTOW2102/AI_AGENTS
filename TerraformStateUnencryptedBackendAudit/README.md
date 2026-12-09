# TerraformStateUnencryptedBackendAudit

Flags Terraform backends storing state files without encryption at rest.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
