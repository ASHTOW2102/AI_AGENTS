# LongPollingConnectionLeakAudit

Flags long-polling HTTP connections that never get an enforced server-side timeout, letting abandoned clients hold connections open indefinitely.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
