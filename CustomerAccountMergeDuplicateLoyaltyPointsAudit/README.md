# CustomerAccountMergeDuplicateLoyaltyPointsAudit

Flags account merge operations that combine loyalty point balances without checking for prior merge history, risking double-counted points from an already-reconciled account.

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
