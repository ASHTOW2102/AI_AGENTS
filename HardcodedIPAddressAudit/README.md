# HardcodedIPAddressAudit

Flags source code that embeds a literal IP address instead of a configurable hostname, breaking portability and often bypassing TLS hostname verification.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
