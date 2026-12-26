# DatabaseColumnTypeMismatchSilentTruncationAudit

Flags columns where the application's allowed input length exceeds the database column's capacity, and the database truncates on write instead of raising an error.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
