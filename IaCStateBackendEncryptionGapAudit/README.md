# IaCStateBackendEncryptionGapAudit

Flags infrastructure-as-code remote state backends that store state (often containing secrets) without encryption at rest.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
