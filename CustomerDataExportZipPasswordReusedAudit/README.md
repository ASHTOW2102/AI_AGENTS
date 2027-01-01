# CustomerDataExportZipPasswordReusedAudit

Flags customer data export archives that are encrypted with the same static password for every export instead of a per-export generated one, especially risky when the archive contains personally identifiable information.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
