# CloudResourcePolicyDriftAudit

Flags cloud resources whose live configuration has drifted from the infrastructure-as-code definition that supposedly manages them, indicating an untracked manual change.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
