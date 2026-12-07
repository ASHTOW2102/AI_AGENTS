# ServerlessVPCConfigLatencyAudit

Flags serverless functions attached to a VPC with no warm ENI pool configured, incurring extra cold-start latency from on-demand network interface creation.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
