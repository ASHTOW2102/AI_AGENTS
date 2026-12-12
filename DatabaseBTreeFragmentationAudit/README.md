# DatabaseBTreeFragmentationAudit

Flags B-tree indexes whose fragmentation exceeds the threshold that degrades range scan performance.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
