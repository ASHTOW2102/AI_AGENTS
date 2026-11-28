# PasswordResetTokenWatch

Flags password reset tokens with no expiry at all, or whose expiry window exceeds the application's own configured maximum.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
