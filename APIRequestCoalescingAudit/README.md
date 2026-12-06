# APIRequestCoalescingAudit

Flags high-traffic read endpoints with no request coalescing/deduplication, letting a thundering herd of identical concurrent requests all miss cache and hit the backend at once.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
