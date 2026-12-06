# CloudSecurityGroupOverpermissiveAudit

Flags security group rules that open a port to 0.0.0.0/0 for a sensitive service port (e.g. SSH, RDP, database ports) instead of a scoped CIDR range.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
