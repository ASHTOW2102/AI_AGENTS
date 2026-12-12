# VPCFlowLogRetentionAudit

Flags VPC flow logs retained for fewer days than compliance requires.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
