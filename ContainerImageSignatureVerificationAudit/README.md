# ContainerImageSignatureVerificationAudit

Flags container runtimes/admission controllers with no image signature verification enforced, allowing an unsigned or tampered image to be pulled and run.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
