# CSRFTokenScopeMismatchAudit

Flags state-changing form endpoints whose CSRF token is validated against a scope broader than the single form it was issued for.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
