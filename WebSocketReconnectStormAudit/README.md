# WebSocketReconnectStormAudit

Flags WebSocket clients that reconnect immediately with no jitter after a disconnect, which turns a brief server restart into a synchronized reconnect storm across the whole fleet.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
