# DatabaseDefaultCredentialAudit

Flags database instances still running with a vendor-default username/password combination.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
