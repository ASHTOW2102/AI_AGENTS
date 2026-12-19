# GitHistorySecretLeakAudit

Flags git repositories where a secret found in the current codebase still exists in an earlier commit even after being 'removed' in a later one, meaning history rewrite or rotation is required.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
