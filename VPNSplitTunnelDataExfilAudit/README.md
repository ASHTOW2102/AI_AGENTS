# VPNSplitTunnelDataExfilAudit

Flags VPN client configurations with split tunneling enabled for endpoints that handle sensitive corporate data.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
