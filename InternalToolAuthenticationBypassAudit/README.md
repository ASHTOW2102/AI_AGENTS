# InternalToolAuthenticationBypassAudit

Flags internal admin/ops tools that rely solely on network-location trust (VPN/IP allowlist) with no application-level authentication, so a compromised internal host gets full access.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
