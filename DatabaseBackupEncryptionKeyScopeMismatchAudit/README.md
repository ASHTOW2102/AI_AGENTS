# DatabaseBackupEncryptionKeyScopeMismatchAudit

Flags database backups encrypted with a key whose access policy is broader than the live database's own access policy, undermining the backup's encryption.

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
