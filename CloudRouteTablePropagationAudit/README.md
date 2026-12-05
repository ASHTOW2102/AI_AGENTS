# CloudRouteTablePropagationAudit

Flags VPC route tables with route propagation enabled from an untrusted or unexpected source, allowing unintended network paths to be injected.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
