# CustomerFacingErrorMessageStackTraceLeakAudit

Flags customer-facing error responses that leak a raw stack trace or SQL fragment, exposing implementation details to anyone who triggers an error.

## Usage

```python
from agent import audit

findings = audit([...])
```

Each finding is a dict with `severity` (`"high"`, `"medium"`, or `"low"`) and `issue` keys.

## Tests

```bash
python -m unittest discover -s tests
```
