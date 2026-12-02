# Realtime Speech to Text

A realtime caption buffer. Partial text can change. A final phrase is locked.

People look this up as `realtime speech to text github` when they want source code they can run, read, and change.

## Features

- push() adds a partial or a final phrase.
- The latest partial is what you display.
- Final phrases stay in order.
- An empty partial is rejected.

## Quick start

```bash
python realtime_speech_to_text.py
python test_realtime_speech_to_text.py
```

## Example

```python
from realtime_speech_to_text import CaptionBuffer
b = CaptionBuffer()
b.push("hel", False)
b.push("hello", True)
print(b.text())
```

## How it fits together

Feed recognizer events into CaptionBuffer. text() is the caption line.

## Limits

The microphone and the model sit in front of this buffer.

Python 3.11 or newer. The standard library is the only dependency. This repo does not contain API keys.

## License

MIT
