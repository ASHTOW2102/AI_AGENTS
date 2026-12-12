# TLSCipherSuiteWeakAudit

Flags TLS listeners offering more weak cipher suites than the configured allowance.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
