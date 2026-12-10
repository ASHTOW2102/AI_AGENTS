# GRPCDeadlinePropagationAudit

Flags gRPC services that do not propagate deadlines to downstream calls, risking resource exhaustion from abandoned work.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
