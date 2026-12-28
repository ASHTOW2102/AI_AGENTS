# PasswordResetTokenReuseAfterConsumptionAudit

Flags password reset flows that don't invalidate the reset token immediately after use, leaving a window where the same token can be replayed.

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
