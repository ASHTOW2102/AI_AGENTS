# DistributedTraceContextDropAudit

Flags service boundaries that fail to propagate the distributed trace context header, breaking end-to-end tracing for that hop.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
