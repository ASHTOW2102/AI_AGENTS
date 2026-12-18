# RedirectOpenURLAudit

Flags redirect endpoints that accept an arbitrary destination URL from user input without validating it against an allow-list.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
