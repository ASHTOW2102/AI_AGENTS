# ArchiveExtractionPathTraversalAudit

Flags archive-extraction code (zip/tar) that writes entries using their raw path without rejecting '../' traversal segments.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
