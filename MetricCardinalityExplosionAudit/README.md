# MetricCardinalityExplosionAudit

Flags metrics whose label set includes a high-cardinality field (like user ID or request ID), which can blow up a time-series database.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
