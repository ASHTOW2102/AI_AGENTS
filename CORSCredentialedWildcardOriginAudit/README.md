# CORSCredentialedWildcardOriginAudit

Flags CORS configurations that combine a wildcard allowed-origin with credentialed requests, which browsers forbid for good reason but misconfigured proxies sometimes still allow.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
