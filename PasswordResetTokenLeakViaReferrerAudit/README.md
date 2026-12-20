# PasswordResetTokenLeakViaReferrerAudit

Flags password-reset pages that embed the reset token in the URL query string while also loading third-party resources, letting the token leak through the Referer header.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
