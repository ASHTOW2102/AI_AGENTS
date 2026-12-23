# OAuthRefreshTokenRotationGapAudit

Flags OAuth clients whose refresh tokens never rotate on use, so a single leaked long-lived refresh token grants indefinite account access.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
