# NginxProxyBufferingSecretLeakAudit

Flags nginx reverse proxy configurations that buffer and log upstream responses containing sensitive headers.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
