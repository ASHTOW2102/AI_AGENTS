# ThirdPartyAPIDeprecationUnmonitoredAudit

Flags third-party API integrations with an announced deprecation date that nobody has entered into a migration backlog, risking a surprise outage on sunset day.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
