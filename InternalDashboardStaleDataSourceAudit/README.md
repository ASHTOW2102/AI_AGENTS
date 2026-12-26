# InternalDashboardStaleDataSourceAudit

Flags actively-viewed internal dashboards that still read from a deprecated or frozen data source, especially ones people rely on to make decisions, so the numbers on screen quietly stop reflecting reality.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
