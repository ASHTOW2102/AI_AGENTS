# LoadTestEnvironmentProductionParityGapAudit

Flags load tests run on an environment sized well below production, especially when the test data volume also does not match, making the pass/fail result meaningless.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
