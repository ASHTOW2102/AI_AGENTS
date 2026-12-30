# CustomerRefundApprovalThresholdBypassViaSplitAudit

Flags refund requests split into multiple smaller transactions each falling just under the manager-approval threshold, a pattern consistent with intentional approval bypass.

## Usage

```python
from agent import audit

findings = audit([...])
```

Each finding is a dict with `severity` (`"high"`, `"medium"`, or `"low"`) and `issue` keys.

## Tests

```bash
python -m unittest discover -s tests
```
