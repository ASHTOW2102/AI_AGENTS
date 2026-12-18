# DeadCodeFeatureFlagAudit

Flags feature flags that have been at 100% rollout for a long time but still gate live code, meaning the flag and its dead branch should have been removed.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
