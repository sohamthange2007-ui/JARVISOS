# Jarvis AI Assistant

Lightweight local assistant that uses speech-to-text, TTS, simple system commands and an AI fallback.

Getting started

1. Create a virtual environment (recommended):

```bash
python -m venv .venv
.\.venv\Scripts\activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Microphone and audio:
- On Windows, allow microphone access. Use `mic_test.py` to list audio devices.

4. Run Jarvis:

```bash
python main.py
```

Notes
- `brain.py` currently uses the `ollama` client. If `ollama` isn't installed or available, `ask()` returns a helpful message.
- `command.py` provides simple system actions (chrome, notepad, calculator). Extend it to add more OS-specific commands.
- Consider adding a proper wake-word engine (Porcupine) and a robust AI backend (OpenAI, local LLMs).
