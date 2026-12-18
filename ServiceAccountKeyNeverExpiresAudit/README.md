# ServiceAccountKeyNeverExpiresAudit

Flags machine/service-account credentials issued without any expiration date, meaning a leaked key stays valid forever.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
