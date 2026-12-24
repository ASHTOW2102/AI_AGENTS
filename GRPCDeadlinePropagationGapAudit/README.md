# GRPCDeadlinePropagationGapAudit

Flags multi-hop gRPC call chains that do not propagate the caller's deadline downstream, so an upstream timeout leaves downstream work running pointlessly.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
