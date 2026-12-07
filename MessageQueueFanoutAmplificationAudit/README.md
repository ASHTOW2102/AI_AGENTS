# MessageQueueFanoutAmplificationAudit

Flags pub/sub topics whose subscriber fanout ratio exceeds the configured threshold, risking a single publish overwhelming downstream consumer capacity.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
