# ServiceMeshRetryStormAudit

Flags service mesh retry policies with no budget cap, allowing cascading retries across the call graph to amplify load during an outage.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
