# LUCA — Voice Assistant (10X Technologies)

LUCA is a local, offline-first voice assistant built in Python. It uses:

- **LLM**: Ollama (`llama3.2`, fallback `mistral`) via `http://localhost:11434`
- **ASR**: open-source **Whisper** (local) — model `base`
- **TTS**: `pyttsx3` offline (fallback to `gTTS` if needed)
- **Audio**: `sounddevice` for microphone recording
- **UI**: terminal UI with `rich`

## Setup

### 1) Install Ollama

Install from `https://ollama.com`.

### 2) Pull a model

```bash
ollama pull llama3.2
```

Optional fallback:

```bash
ollama pull mistral
```

### 3) Install Python dependencies

From this folder:

```bash
pip install -r requirements.txt
```

Notes:
- On Windows, `sounddevice` may require the Microsoft C++ Build Tools in some environments.
- Whisper uses `ffmpeg` in many setups. If you run into Whisper audio/codec errors, install `ffmpeg` and ensure it is on your PATH.

## Run

### Interactive assistant

```bash
python -m luca_assistant.main
```

Or:

```bash
python luca_assistant/main.py
```

### Identity demo (text-only)

```bash
python demo.py
```

This runs 3 prompts to verify LUCA naturally identifies as **LUCA from 10X Technologies** without using any system prompt.

