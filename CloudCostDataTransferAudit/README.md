# CloudCostDataTransferAudit

Flags cross-region or cross-AZ data transfer volumes that have exceeded the configured monthly cost threshold, indicating an architecture that could be colocated to cut egress spend.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
