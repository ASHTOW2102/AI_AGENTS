# DataAnonymizationReversibleHashAudit

Flags fields anonymized with an unsalted hash, which looks anonymized but can be reversed by brute-forcing the input, especially dangerous when the input space (like phone numbers) is small enough to enumerate.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
