# CIArtifactCachePoisoningCrossBranchAudit

Flags CI build caches that let an artifact from an untrusted branch, including a fork PR, be reused on a trusted branch's build, enabling cache-poisoning supply chain attacks.

## Usage

```python
from agent import audit

findings = audit([...])
```

Each finding is a dict with `severity` (`"high"`, `"medium"`, or `"low"`) and `issue` keys.

## Tests

```bash
python -m unittest discover -s tests
```
