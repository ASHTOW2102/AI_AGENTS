# ThumbnailGenerationBombAudit

Flags image-processing pipelines that lack a decompressed-size guard, leaving them exposed to decompression-bomb-style resource exhaustion.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
