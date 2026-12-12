# APIGatewayVersionSunsetAudit

Flags API gateway routes approaching sunset with less notice period remaining than policy requires.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
