# EmployeeLaptopDiskEncryptionStatusUnverifiedAudit

Flags employee laptops whose full-disk encryption status has never been centrally verified by an MDM check-in, especially for devices whose user holds access to customer data, risking unencrypted data exposure if the device is lost.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
