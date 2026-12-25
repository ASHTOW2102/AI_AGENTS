# APIErrorResponseInformationLeakAudit

Flags public API endpoints whose error responses leak stack traces or internal hostnames, handing attackers a free reconnaissance map.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
