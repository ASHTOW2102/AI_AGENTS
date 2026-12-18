# PostLoginSessionTokenReissueGapAudit

Flags login flows that keep the pre-authentication session token instead of issuing a fresh one on successful login.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
