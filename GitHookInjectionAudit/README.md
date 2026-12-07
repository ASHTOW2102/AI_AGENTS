# GitHookInjectionAudit

Flags repositories where client-side git hooks are tracked in a directory that gets symlinked or copied into .git/hooks automatically on checkout, letting a malicious commit execute arbitrary code on clone.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
