# SecretsEnvironmentVariableInheritanceAudit

Flags processes that spawn child processes which inherit the full parent environment while that environment contains secrets, handing every child process credentials it may not need.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
