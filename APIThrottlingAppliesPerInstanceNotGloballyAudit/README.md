# APIThrottlingAppliesPerInstanceNotGloballyAudit

Flags API rate limiting implementations that enforce their limit independently per server instance rather than against a shared global counter, especially when traffic is load-balanced across many instances, letting a caller multiply their effective limit by the instance count.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
