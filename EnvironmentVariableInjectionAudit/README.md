# EnvironmentVariableInjectionAudit

Flags process-spawning code that forwards user-controlled input into a child process's environment variables without sanitization.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
