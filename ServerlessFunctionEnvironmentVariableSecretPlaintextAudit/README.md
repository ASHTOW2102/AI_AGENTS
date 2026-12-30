# ServerlessFunctionEnvironmentVariableSecretPlaintextAudit

Flags serverless function configurations that store a secret as a plaintext environment variable instead of a secrets manager reference.

## Usage

```python
from agent import audit

findings = audit([...])
```

Each finding is a dict with `severity` (`"high"`, `"medium"`, or `"low"`) and `issue` keys.

## Tests

```bash
python -m unittest discover -s tests
```
