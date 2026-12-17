# TLSCertificateChainIncompleteAudit

Flags TLS endpoints serving a leaf certificate without the full intermediate chain, which breaks validation for some clients.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
