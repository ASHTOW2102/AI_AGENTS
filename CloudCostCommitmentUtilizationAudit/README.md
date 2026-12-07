# CloudCostCommitmentUtilizationAudit

Flags committed-use/savings-plan commitments whose actual utilization ratio has fallen below the configured minimum, indicating the account is paying for unused committed capacity.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
