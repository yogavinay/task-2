from __future__ import annotations

import time
from typing import Optional

import numpy as np
import sounddevice as sd
from rich.console import Console
from rich.live import Live
from rich.text import Text

console = Console()


def record_audio(duration: float, sample_rate: int) -> np.ndarray:
    duration = float(duration)
    sample_rate = int(sample_rate)

    # 0.5s leading silence to avoid clipping / start-up artifacts
    lead_silence_s = 0.5
    lead_samples = int(lead_silence_s * sample_rate)

    frames = int(duration * sample_rate)
    total_frames = lead_samples + frames

    audio = np.zeros((total_frames,), dtype=np.float32)

    with Live(console=console, refresh_per_second=10) as live:
        for remaining in range(int(duration), 0, -1):
            live.update(Text(f"Recording... {remaining}s", style="bold yellow"))
            time.sleep(1)
        live.update(Text("Recording... 0s", style="bold yellow"))

    recording = sd.rec(
        frames=frames,
        samplerate=sample_rate,
        channels=1,
        dtype="float32",
        blocking=True,
    ).reshape(-1)

    audio[lead_samples:] = recording
    return audio

