# CloudSecurityGroupOverlapAudit

Flags security groups that open a sensitive administrative port (SSH, RDP) to 0.0.0.0/0.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
