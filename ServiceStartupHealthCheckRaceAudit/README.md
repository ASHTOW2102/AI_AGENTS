# ServiceStartupHealthCheckRaceAudit

Flags services whose health check passes and starts receiving live traffic before the service has actually confirmed its downstream dependency connections are ready, causing a wave of early errors on every deploy.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
