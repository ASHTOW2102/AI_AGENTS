# ContainerUnnecessaryPrivilegeAudit

Flags container definitions running in privileged mode or with excessive Linux capabilities when the workload does not need host device access.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
