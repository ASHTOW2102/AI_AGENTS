# APIGatewayCORSWildcardWithCredentialsAudit

Flags CORS configurations combining a wildcard or reflected origin with credentialed requests allowed, which either breaks in-browser or silently accepts credentialed requests from any origin.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
