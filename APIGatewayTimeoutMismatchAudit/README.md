# APIGatewayTimeoutMismatchAudit

Flags API gateway routes whose timeout is shorter than the upstream service's own timeout, cutting off requests that the upstream would have completed successfully.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
