# DependencyUpdatePRAutoMergeUngatedAudit

Flags repos that auto-merge major dependency version bumps, especially without requiring CI to pass first, letting a breaking upstream release land unreviewed.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
