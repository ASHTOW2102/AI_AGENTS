# KubernetesAdmissionWebhookFailurePolicyAudit

Flags validating/mutating admission webhooks configured with failurePolicy: Ignore, meaning requests proceed unchecked when the webhook is unreachable.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
