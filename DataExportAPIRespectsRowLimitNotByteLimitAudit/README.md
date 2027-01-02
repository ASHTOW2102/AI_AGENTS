# DataExportAPIRespectsRowLimitNotByteLimitAudit

Flags data export API endpoints that cap the number of rows returned per page but not the total response byte size, especially when rows can contain large blob or free-text fields, letting a capped-row request still return an unbounded response payload.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
