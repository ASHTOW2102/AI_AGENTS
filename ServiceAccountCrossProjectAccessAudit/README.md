# ServiceAccountCrossProjectAccessAudit

Flags service accounts whose grants reach outside their home project, especially with admin-level access, widening the blast radius if that account's key ever leaks.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
