# APIGRPCDeadlineMissingAudit

Flags gRPC client calls made with no deadline set, letting a hung downstream service block the caller indefinitely instead of failing fast.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
