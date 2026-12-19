# LoadTestDataPollutionAudit

Flags load-testing jobs that write synthetic data into a database without a clear marker, risking pollution of production analytics.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
