# DockerImageLayerSecretBakedInAudit

Flags container images with a secret written into an intermediate build layer, which stays extractable from the image history even after a later layer deletes the file, especially dangerous for publicly pushed images.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
