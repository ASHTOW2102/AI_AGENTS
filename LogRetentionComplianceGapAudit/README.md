# LogRetentionComplianceGapAudit

Flags log streams whose configured retention falls short of the compliance-mandated minimum, with audit-log shortfalls treated as high severity.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
