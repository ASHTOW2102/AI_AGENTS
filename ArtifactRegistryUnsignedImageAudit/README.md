# ArtifactRegistryUnsignedImageAudit

Flags container images in the registry that lack a verified signature before deployment.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
