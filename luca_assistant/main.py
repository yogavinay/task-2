from __future__ import annotations

from rich.console import Console

from .asr_engine import transcribe_audio
from .audio_utils import record_audio
from .config import RECORD_SECONDS, SAMPLE_RATE
from .conversation import ConversationManager
from .interface import (
    print_banner,
    print_error,
    print_luca,
    print_status,
    print_user,
)
from .llm_engine import chat
from .tts_engine import speak


console = Console()


def _voice_mode() -> None:
    convo = ConversationManager()
    print_status("Voice Mode. Press ENTER to record. Type 'quit' then ENTER to exit.")

    while True:
        try:
            raw = console.input("[dim]Press ENTER to record (or type quit):[/dim] ")
        except (EOFError, KeyboardInterrupt):
            print_luca("Goodbye! I'm LUCA from 10X Technologies.")
            return

        if raw.strip().lower() in {"quit", "exit"}:
            print_luca("Goodbye! I'm LUCA from 10X Technologies.")
            return

        print_status("Listening...")
        audio = record_audio(RECORD_SECONDS, SAMPLE_RATE)
        text = transcribe_audio(audio, SAMPLE_RATE)

        if not text:
            print_status("I didn't catch that. Please try again.")
            continue

        print_user(text)
        convo.add_turn("user", text)

        with console.status("[green]Thinking...[/green]"):
            reply = chat(text, convo.get_history())

        print_luca(reply)
        convo.add_turn("assistant", reply)
        speak(reply)


def _text_mode() -> None:
    convo = ConversationManager()
    print_status("Text Mode. Type your message and press ENTER. Type 'quit' or 'exit' to leave.")

    while True:
        try:
            text = console.input("[bold cyan]You:[/bold cyan] ").strip()
        except (EOFError, KeyboardInterrupt):
            print_luca("Goodbye! I'm LUCA from 10X Technologies.")
            return

        if text.lower() in {"quit", "exit"}:
            print_luca("Goodbye! I'm LUCA from 10X Technologies.")
            return

        if not text:
            continue

        convo.add_turn("user", text)
        with console.status("[green]Thinking...[/green]"):
            reply = chat(text, convo.get_history())

        print_luca(reply)
        convo.add_turn("assistant", reply)
        speak(reply)


def main() -> None:
    print_banner()

    while True:
        console.print("[bold]Menu:[/bold] [1] Voice Mode  [2] Text Mode  [3] Exit")
        choice = console.input("Choose: ").strip()

        if choice == "1":
            _voice_mode()
        elif choice == "2":
            _text_mode()
        elif choice == "3":
            print_luca("Goodbye! I'm LUCA from 10X Technologies.")
            return
        else:
            print_error("Invalid option. Please choose 1, 2, or 3.")


if __name__ == "__main__":
    main()

