# GitSubmoduleUnpinnedRefAudit

Flags git submodules configured to track a branch rather than a pinned commit, so a routine clone or update can silently pull in unreviewed upstream changes.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
