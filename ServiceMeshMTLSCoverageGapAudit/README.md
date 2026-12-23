# ServiceMeshMTLSCoverageGapAudit

Flags services with mTLS disabled entirely while handling sensitive data, or left in permissive mode where plaintext traffic is still silently accepted.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
