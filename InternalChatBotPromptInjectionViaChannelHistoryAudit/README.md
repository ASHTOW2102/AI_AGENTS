# InternalChatBotPromptInjectionViaChannelHistoryAudit

Flags internal chatbot integrations that feed raw channel message history into an LLM prompt unsanitized, letting any member plant an instruction the bot later follows.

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
