# CustomerLoyaltyPointsExpiryNotCommunicatedAudit

Flags loyalty program point balances that expire on a fixed schedule without the customer ever receiving an advance notice, leading to point balances silently vanishing and a predictable wave of support complaints.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
