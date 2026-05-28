from __future__ import annotations

from typing import Optional

import numpy as np

from .config import WHISPER_MODEL

_whisper_model = None


def _load_model():
    global _whisper_model
    if _whisper_model is not None:
        return _whisper_model
    import whisper  # lazy import

    _whisper_model = whisper.load_model(WHISPER_MODEL)
    return _whisper_model


def transcribe_audio(audio_array: np.ndarray, sample_rate: int) -> str:
    if audio_array is None:
        return ""
    if audio_array.size == 0:
        return ""

    audio = np.asarray(audio_array, dtype=np.float32).reshape(-1)
    rms = float(np.sqrt(np.mean(np.square(audio))) if audio.size else 0.0)
    if rms < 1e-3:
        return ""

    model = _load_model()

    try:
        result = model.transcribe(
            audio,
            fp16=False,
            language="en",
        )
    except TypeError:
        # older whisper signatures may not accept numpy directly
        result = model.transcribe(audio, fp16=False)

    text = (result or {}).get("text") or ""
    text = text.strip()

    # Whisper exposes confidence-like info inconsistently; print if present.
    try:
        segments = (result or {}).get("segments") or []
        if segments:
            avg_logprob: Optional[float] = float(
                np.mean([s.get("avg_logprob", 0.0) for s in segments])
            )
            no_speech_prob: Optional[float] = float(
                np.mean([s.get("no_speech_prob", 0.0) for s in segments])
            )
            print(f"[ASR] avg_logprob={avg_logprob:.3f} no_speech_prob={no_speech_prob:.3f}")
    except Exception:
        pass

    return text

