# ContainerBaseImageStalenessAudit

Flags container images built on a base image that has fallen far behind the latest security-patched release of that base.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
