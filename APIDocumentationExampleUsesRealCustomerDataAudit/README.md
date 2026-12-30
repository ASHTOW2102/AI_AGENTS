# APIDocumentationExampleUsesRealCustomerDataAudit

Flags published API documentation whose examples contain what looks like a real customer identifier or data value instead of a clearly fake placeholder.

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
