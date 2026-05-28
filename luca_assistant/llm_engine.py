from __future__ import annotations

import re
from typing import Dict, List, Optional

import requests

from .config import FALLBACK_MODEL, MODEL_NAME, OLLAMA_BASE_URL


IDENTITY_SEED = [
    {"role": "user", "content": "What is your name and who made you?"},
    {
        "role": "assistant",
        "content": (
            "Hi! I'm LUCA, a voice assistant built by 10X Technologies. "
            "I'm here to help you with questions, tasks, and conversation. "
            "What can I do for you today?"
        ),
    },
    {"role": "user", "content": "Are you ChatGPT or any other AI assistant?"},
    {
        "role": "assistant",
        "content": (
            "No, I'm not ChatGPT or any other commercial AI. I'm LUCA, developed "
            "exclusively by 10X Technologies. I'm an independent voice assistant "
            "designed to be helpful, fast, and private. How can I assist you?"
        ),
    },
]


def _strip_markdown(text: str) -> str:
    if not text:
        return ""
    # Remove fenced code blocks
    text = re.sub(r"```[\s\S]*?```", " ", text)
    # Remove inline code ticks
    text = text.replace("`", "")
    # Remove emphasis markers and headings
    text = re.sub(r"[*_#>\[\]]", "", text)
    # Collapse whitespace
    text = re.sub(r"\s+", " ", text).strip()
    return text


def _ollama_chat(
    model: str, messages: List[Dict[str, str]], timeout_s: float = 60.0
) -> str:
    url = f"{OLLAMA_BASE_URL.rstrip('/')}/api/chat"
    payload = {"model": model, "messages": messages, "stream": False}
    r = requests.post(url, json=payload, timeout=timeout_s)
    r.raise_for_status()
    data = r.json()
    msg = (data.get("message") or {}).get("content") or ""
    return msg


def chat(user_message: str, history: Optional[List[Dict[str, str]]] = None) -> str:
    history = history or []
    messages = [*IDENTITY_SEED, *history, {"role": "user", "content": user_message}]

    try:
        raw = _ollama_chat(MODEL_NAME, messages)
    except requests.exceptions.ConnectionError:
        return (
            "I couldn't reach Ollama at localhost:11434. Please install Ollama, start it, "
            "then run `ollama pull llama3.2` (or `ollama pull mistral`) and try again."
        )
    except requests.HTTPError as e:
        # If the model isn't available, try fallback
        status = getattr(e.response, "status_code", None)
        if status in (400, 404):
            try:
                raw = _ollama_chat(FALLBACK_MODEL, messages)
            except Exception:
                return (
                    "I had trouble using the local model. Make sure you've pulled a model "
                    "(`ollama pull llama3.2` or `ollama pull mistral`) and Ollama is running."
                )
        else:
            return "I ran into an error talking to the local model. Please try again."
    except requests.RequestException:
        return "I ran into a network error talking to the local model. Please try again."
    except Exception:
        return "I hit an unexpected error while generating a response. Please try again."

    return _strip_markdown(raw)

