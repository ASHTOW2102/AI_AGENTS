# CloudIAMWildcardPermissionAudit

Flags IAM policies that grant wildcard ("*") actions or resources, giving far broader access than the role actually needs.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
