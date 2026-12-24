# TranslationStringPlaceholderMismatchAudit

Flags translated strings that dropped a placeholder token present in the source string, which can crash string formatting at runtime for user-facing error messages.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
