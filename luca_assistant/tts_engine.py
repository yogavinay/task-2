from __future__ import annotations

import os
import re
import tempfile

from .config import TTS_ENGINE


def _strip_for_speech(text: str) -> str:
    if not text:
        return ""
    # Remove fenced code blocks and markdown symbols
    text = re.sub(r"```[\s\S]*?```", " ", text)
    text = re.sub(r"[`*_#>\[\]~]", "", text)
    # Remove most emoji / symbols
    text = re.sub(
        r"[\U00010000-\U0010ffff]",  # noqa: RUF001
        "",
        text,
    )
    text = re.sub(r"\s+", " ", text).strip()
    return text


_pyttsx3_engine = None


def _speak_pyttsx3(text: str) -> None:
    global _pyttsx3_engine
    import pyttsx3

    if _pyttsx3_engine is None:
        _pyttsx3_engine = pyttsx3.init()
        _pyttsx3_engine.setProperty("rate", 175)
        _pyttsx3_engine.setProperty("volume", 1.0)

    _pyttsx3_engine.say(text)
    _pyttsx3_engine.runAndWait()


def _speak_gtts(text: str) -> None:
    from gtts import gTTS
    from playsound import playsound

    with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as f:
        tmp_path = f.name

    try:
        gTTS(text=text, lang="en").save(tmp_path)
        playsound(tmp_path)
    finally:
        try:
            os.remove(tmp_path)
        except OSError:
            pass


def speak(text: str) -> None:
    clean = _strip_for_speech(text)
    if not clean:
        return

    prefer = (TTS_ENGINE or "pyttsx3").lower().strip()

    if prefer == "gtts":
        try:
            _speak_gtts(clean)
            return
        except Exception:
            pass

    try:
        _speak_pyttsx3(clean)
    except Exception:
        try:
            _speak_gtts(clean)
        except Exception:
            # As a last resort: silent fail (terminal UI still shows text).
            return

