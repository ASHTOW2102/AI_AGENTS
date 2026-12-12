# TerraformDriftDetectionAudit

Flags Terraform-managed infrastructure with more drifted resources than the acceptable threshold.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
