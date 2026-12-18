# APIKeyScopeOverreachAudit

Flags issued API keys whose granted permission scope is far broader than what their actual call history has ever used.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
