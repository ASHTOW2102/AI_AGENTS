# EnvFileExposureScout

Flags web servers that serve dotfiles with a .env file present in the webroot, exposing every secret it contains to a direct URL request.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
