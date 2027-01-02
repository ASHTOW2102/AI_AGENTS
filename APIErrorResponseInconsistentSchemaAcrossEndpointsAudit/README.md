# APIErrorResponseInconsistentSchemaAcrossEndpointsAudit

Flags API surfaces where different endpoints return error responses in incompatible shapes, especially when there's no documented shared error contract, forcing every client integration to special-case error parsing per endpoint.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
