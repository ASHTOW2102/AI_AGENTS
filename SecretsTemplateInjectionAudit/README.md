# SecretsTemplateInjectionAudit

Flags secrets templating systems that render user-controlled input through the same template engine used to inject secret values, risking template injection that exfiltrates other secrets.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
