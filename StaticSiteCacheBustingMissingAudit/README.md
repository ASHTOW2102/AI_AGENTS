# StaticSiteCacheBustingMissingAudit

Flags static asset references (JS/CSS bundles) served without a content hash or version query string, causing stale assets to stick around behind a CDN after a deploy.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
